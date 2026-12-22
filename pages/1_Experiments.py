
import streamlit as st
import pandas as pd

from src.database import (
    initialize_database,
    add_experiment,
    get_experiments,
    update_experiment,
    delete_experiment
)

# page config

st.set_page_config(
    page_title="Experiments | ML Studio",
    page_icon="📁",
    layout="wide"
)

initialize_database()

st.title("📁 Experiment Management")

st.markdown(
    "Register, organize, and manage your machine learning experiments."
)

st.divider()

# load experiments

experiments = get_experiments()

# summary metrics

total = len(experiments)
completed = sum(
    exp["status"] == "Completed" for exp in experiments
)
running = sum(
    exp["status"] == "Running" for exp in experiments
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Experiments", total)
col2.metric("Completed", completed)
col3.metric("Running", running)

st.divider()

# the tabs

tab_add, tab_view, tab_edit, tab_delete = st.tabs([
    "➕ Add Experiment",
    "📋 View Experiments",
    "✏️ Edit Experiment",
    "🗑️ Delete Experiment"
])


# add experiment

with tab_add:

    st.subheader("Register a New Experiment")

    with st.form("add_experiment_form"):

        name = st.text_input(
            "Experiment Name",
            placeholder="e.g. ResNet-34 Flower Classification"
        )

        col1, col2 = st.columns(2)

        with col1:
            model_type = st.selectbox(
                "Model Architecture",
                [
                    "CNN",
                    "Transformer",
                    "RNN",
                    "MLP",
                    "Ensemble",
                    "Other"
                ]
            )

            dataset = st.text_input(
                "Dataset",
                placeholder="e.g. Oxford Flowers 102"
            )

            accuracy = st.number_input(
                "Accuracy (%)",
                min_value=0.0,
                max_value=100.0,
                value=0.0,
                step=0.1
            )

            precision = st.number_input(
                "Precision (%)",
                min_value=0.0,
                max_value=100.0,
                value=0.0,
                step=0.1
            )

        with col2:
            recall = st.number_input(
                "Recall (%)",
                min_value=0.0,
                max_value=100.0,
                value=0.0,
                step=0.1
            )

            f1_score = st.number_input(
                "F1 Score (%)",
                min_value=0.0,
                max_value=100.0,
                value=0.0,
                step=0.1
            )

            loss = st.number_input(
                "Loss",
                min_value=0.0,
                value=0.0,
                step=0.01
            )

            training_time = st.number_input(
                "Training Time (minutes)",
                min_value=0.0,
                value=0.0,
                step=0.5
            )

        status = st.selectbox(
            "Experiment Status",
            ["Completed", "Running", "Failed"]
        )

        notes = st.text_area(
            "Notes",
            placeholder="Describe the experiment, hyperparameters, observations, etc."
        )

        submitted = st.form_submit_button(
            "Save Experiment",
            use_container_width=True
        )

        if submitted:

            if not name.strip():
                st.error("Please enter an experiment name.")

            elif not dataset.strip():
                st.error("Please enter a dataset name.")

            else:

                experiment = {
                    "name": name.strip(),
                    "model_type": model_type,
                    "dataset": dataset.strip(),
                    "accuracy": accuracy,
                    "precision": precision,
                    "recall": recall,
                    "f1_score": f1_score,
                    "loss": loss,
                    "training_time": training_time,
                    "status": status,
                    "notes": notes.strip()
                }

                try:
                    experiment_id = add_experiment(experiment)

                    st.success(
                        f"Experiment #{experiment_id} saved successfully!"
                    )

                    st.rerun()

                except Exception as error:
                    st.error(f"Could not save experiment: {error}")


# view experiments

with tab_view:

    st.subheader("Registered Experiments")

    if not experiments:

        st.info(
            "No experiments registered yet. "
            "Use the Add Experiment tab to create your first record."
        )

    else:

        search = st.text_input(
            "Search experiments",
            placeholder="Search by name, model, or dataset..."
        )

        filtered = [
            exp for exp in experiments
            if search.lower() in (
                exp["name"] + " " +
                exp["model_type"] + " " +
                exp["dataset"]
            ).lower()
        ]

        if filtered:

            display_data = pd.DataFrame(filtered)

            columns = [
                "id",
                "name",
                "model_type",
                "dataset",
                "accuracy",
                "precision",
                "recall",
                "f1_score",
                "loss",
                "training_time",
                "status",
                "created_at"
            ]

            st.dataframe(
                display_data[columns],
                use_container_width=True,
                hide_index=True,
                column_config={
                    "id": "ID",
                    "name": "Experiment",
                    "model_type": "Model",
                    "dataset": "Dataset",
                    "accuracy": st.column_config.NumberColumn(
                        "Accuracy (%)", format="%.2f"
                    ),
                    "precision": st.column_config.NumberColumn(
                        "Precision (%)", format="%.2f"
                    ),
                    "recall": st.column_config.NumberColumn(
                        "Recall (%)", format="%.2f"
                    ),
                    "f1_score": st.column_config.NumberColumn(
                        "F1 Score (%)", format="%.2f"
                    ),
                    "loss": st.column_config.NumberColumn(
                        "Loss", format="%.4f"
                    ),
                    "training_time": st.column_config.NumberColumn(
                        "Training Time (min)", format="%.2f"
                    )
                }
            )

        else:
            st.warning("No matching experiments found.")


# edit experiment

with tab_edit:

    st.subheader("Update an Experiment")

    if not experiments:

        st.info("There are no experiments available to edit.")

    else:

        experiment_options = {
            f"#{exp['id']} — {exp['name']}": exp
            for exp in experiments
        }

        selected_label = st.selectbox(
            "Select an experiment",
            list(experiment_options.keys()),
            key="edit_experiment_selection"
        )

        selected = experiment_options[selected_label]

        with st.form("edit_experiment_form"):

            edit_name = st.text_input(
                "Experiment Name",
                value=selected["name"]
            )

            col1, col2 = st.columns(2)

            model_options = [
                "CNN",
                "Transformer",
                "RNN",
                "MLP",
                "Ensemble",
                "Other"
            ]

            current_model = selected["model_type"]

            if current_model not in model_options:
                model_options.append(current_model)

            with col1:

                edit_model = st.selectbox(
                    "Model Architecture",
                    model_options,
                    index=model_options.index(current_model)
                )

                edit_dataset = st.text_input(
                    "Dataset",
                    value=selected["dataset"]
                )

                edit_accuracy = st.number_input(
                    "Accuracy (%)",
                    min_value=0.0,
                    max_value=100.0,
                    value=float(selected["accuracy"] or 0),
                    step=0.1
                )

                edit_precision = st.number_input(
                    "Precision (%)",
                    min_value=0.0,
                    max_value=100.0,
                    value=float(selected["precision"] or 0),
                    step=0.1
                )

            with col2:

                edit_recall = st.number_input(
                    "Recall (%)",
                    min_value=0.0,
                    max_value=100.0,
                    value=float(selected["recall"] or 0),
                    step=0.1
                )

                edit_f1 = st.number_input(
                    "F1 Score (%)",
                    min_value=0.0,
                    max_value=100.0,
                    value=float(selected["f1_score"] or 0),
                    step=0.1
                )

                edit_loss = st.number_input(
                    "Loss",
                    min_value=0.0,
                    value=float(selected["loss"] or 0),
                    step=0.01
                )

                edit_time = st.number_input(
                    "Training Time (minutes)",
                    min_value=0.0,
                    value=float(selected["training_time"] or 0),
                    step=0.5
                )

            status_options = ["Completed", "Running", "Failed"]

            edit_status = st.selectbox(
                "Status",
                status_options,
                index=status_options.index(selected["status"])
            )

            edit_notes = st.text_area(
                "Notes",
                value=selected["notes"] or ""
            )

            update_submitted = st.form_submit_button(
                "Update Experiment",
                use_container_width=True
            )

            if update_submitted:

                if not edit_name.strip() or not edit_dataset.strip():

                    st.error("Experiment name and dataset are required.")

                else:

                    updated_experiment = {
                        "name": edit_name.strip(),
                        "model_type": edit_model,
                        "dataset": edit_dataset.strip(),
                        "accuracy": edit_accuracy,
                        "precision": edit_precision,
                        "recall": edit_recall,
                        "f1_score": edit_f1,
                        "loss": edit_loss,
                        "training_time": edit_time,
                        "status": edit_status,
                        "notes": edit_notes.strip()
                    }

                    try:

                        success = update_experiment(
                            selected["id"],
                            updated_experiment
                        )

                        if success:
                            st.success("Experiment updated successfully!")
                            st.rerun()
                        else:
                            st.error("Experiment could not be found.")

                    except Exception as error:
                        st.error(f"Update failed: {error}")


# delete experiment

with tab_delete:

    st.subheader("Delete an Experiment")

    if not experiments:

        st.info("There are no experiments available to delete.")

    else:

        delete_options = {
            f"#{exp['id']} — {exp['name']}": exp
            for exp in experiments
        }

        delete_label = st.selectbox(
            "Select an experiment to delete",
            list(delete_options.keys()),
            key="delete_experiment_selection"
        )

        selected_delete = delete_options[delete_label]

        st.warning(
            f"You are about to delete: {selected_delete['name']}"
        )

        confirm_delete = st.checkbox(
            "I understand that this action cannot be undone."
        )

        if st.button(
            "Delete Experiment",
            type="primary",
            disabled=not confirm_delete
        ):

            try:

                success = delete_experiment(selected_delete["id"])

                if success:
                    st.success("Experiment deleted successfully!")
                    st.rerun()
                else:
                    st.error("Experiment could not be found.")

            except Exception as error:
                st.error(f"Deletion failed: {error}")


# footer

st.divider()

st.caption("ML Experiment Studio · Experiment Management")

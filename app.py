import streamlit as st

from database import (
    create_table,
    add_task,
    get_tasks,
    update_status,
    delete_task
)


create_table()


st.set_page_config(
    page_title="LifePilot AI",
    page_icon="🚀"
)



st.title("🚀 LifePilot AI - Smart Task Manager")

st.write(
    "Manage your daily tasks efficiently."
)



# ADD TASK

st.sidebar.header("➕ Add Task")


task = st.sidebar.text_area(
    "Enter Task"
)


priority = st.sidebar.selectbox(
    "Priority",
    ["High","Medium","Low"]
)



if st.sidebar.button("Add Task"):


    if task:


        add_task(
            task,
            priority
        )


        st.sidebar.success(
            "Task Added"
        )


        st.rerun()



# DISPLAY TASKS


st.header("📋 Tasks")


tasks = get_tasks()


completed = 0



for t in tasks:


    task_id = t[0]

    title = t[1]

    pr = t[2]

    status = t[3]


    if status == "Completed":

        completed += 1



    st.subheader(title)


    st.write(
        f"Priority: {pr}"
    )


    st.write(
        f"Status: {status}"
    )



    if status == "Pending":


        if st.button(
            "Complete",
            key=task_id
        ):


            update_status(
                task_id,
                "Completed"
            )

            st.rerun()



    if st.button(
        "Delete",
        key=f"d{task_id}"
    ):


        delete_task(
            task_id
        )

        st.rerun()


    st.divider()





# PROGRESS


st.header("📊 Progress")


if len(tasks)>0:


    progress = completed / len(tasks)


    st.progress(progress)


    st.write(
        f"{completed}/{len(tasks)} completed"
    )





# PRODUCTIVITY


st.header("✨ Productivity Advice")


if st.button("Generate Advice"):


    pending = []


    for t in tasks:

        if t[3]=="Pending":

            pending.append(t[1])



    if pending:


        st.success(
            "Today's Plan:"
        )


        for i,x in enumerate(pending):

            st.write(
                f"{i+1}. {x}"
            )


        st.info(
            "Complete high priority tasks first and divide large tasks into smaller steps."
        )


    else:


        st.write(
            "No pending tasks!"
        )
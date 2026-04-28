import streamlit as st
st.title("STUDENT MANAGEMENT SYSTEM")

if "students" not in st.session_state:
    st.session_state.students=[]

st.header("ADD STUDENT")

name=st.text_input("ENTER NAME:")
marks=st.number_input("ENTER THE MARKS:",min_value=0,max_value=100)

if st.button("ADD STUDENT"):
    if name!="":
        st.session_state.students.append({
            "name":name,
            "marks":marks
        })
        st.success("STUDENT ADDED")
    else:
        st.warning("ENTER VALID NAME")

st.header("STUDENT LIST")

if len(st.session_state.students)==0:
    st.write("NO STUDENTS ADDED")
else:
    for s in st.session_state.students:
        st.write(s["name"],"-->",s["marks"])

st.header("UPDATE MARKS")

update_name=st.text_input("ENTER THE NAME TO BE UPDATED:")
new_marks=st.number_input("new marks:",min_value=0,max_value=100,key="update")

if st.button("update"):
    found=False
    for s in st.session_state.students:
        if s["name"]==update_name:
            s["marks"]=new_marks
            st.success("MARKS UPDATED")
            found=True
            break
    if not found:
        st.error("STUDENTS NOT FOUND")


st.header("TOP STUDENT")
if st.button("show top student"):
    if len(st.session_state.students)==0:
        st.warning("no data is available")
    else:
        max_marks=0
        for s in st.session_state.students:
            if s["marks"]>max_marks:
                max_marks=s["marks"]
        st.subheader("Top student(s):")
        for s in st.session_state.students:
            if s["marks"]==max_marks:
                st.write(s["name"])

st.header("DELETE STUDENT")

delete_name = st.text_input("ENTER THE NAME TO DELETE:")

if st.button("DELETE"):
    found = False
    # We look through the list
    for i in range(len(st.session_state.students)):
        if st.session_state.students[i]["name"] == delete_name:
            # Remove the student at that index
            st.session_state.students.pop(i)
            st.success(f"STUDENT {delete_name} DELETED")
            found = True
            
            break
            
    if not found:
        st.error("STUDENT NOT FOUND")
    
    # This line refreshes the app so the list updates immediately
    st.rerun()





    







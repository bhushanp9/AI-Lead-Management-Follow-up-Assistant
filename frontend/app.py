
import streamlit as st
import requests
import pandas as pd
import plotly.express as px


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Lead Assistant",
    page_icon="🤖",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"


# ==========================================
# 2. API HELPER FUNCTIONS
# ==========================================

def show_api_error(error):
    """Display useful FastAPI error details."""
    if isinstance(error, requests.HTTPError) and error.response is not None:
        try:
            detail = error.response.json().get(
                "detail", error.response.text
            )
        except ValueError:
            detail = error.response.text

        st.error(f"API Error ({error.response.status_code}): {detail}")
    else:
        st.error(f"Request failed: {error}")


def get_leads():
    try:
        response = requests.get(
            f"{API_URL}/leads",
            timeout=30
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as e:
        show_api_error(e)
        return []


def create_lead(lead_data):
    response = requests.post(
        f"{API_URL}/leads",
        json=lead_data,
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def update_lead(lead_id, lead_data):
    response = requests.patch(
        f"{API_URL}/leads/{lead_id}",
        json=lead_data,
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def delete_lead(lead_id):
    response = requests.delete(
        f"{API_URL}/leads/{lead_id}",
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def get_interactions(lead_id):
    response = requests.get(
        f"{API_URL}/leads/{lead_id}/interactions",
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def add_interaction(lead_id, interaction_data):
    response = requests.post(
        f"{API_URL}/leads/{lead_id}/interactions",
        json=interaction_data,
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def score_lead(lead_id):
    response = requests.post(
        f"{API_URL}/leads/{lead_id}/score",
        timeout=120
    )
    response.raise_for_status()
    return response.json()


def get_summary(lead_id):
    response = requests.post(
        f"{API_URL}/leads/{lead_id}/summary",
        timeout=120
    )
    response.raise_for_status()
    return response.json()


def get_followup(lead_id):
    response = requests.post(
        f"{API_URL}/leads/{lead_id}/follow-up",
        timeout=120
    )
    response.raise_for_status()
    return response.json()


# ==========================================
# 3. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🤖 AI Lead Assistant")

st.sidebar.caption("Intelligent Sales Management Platform")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Manage Leads",
        "Add Lead",
        "Interactions",
        "AI Assistant",
        "Import CSV"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Powered by Python, FastAPI, SQLite and Google Gemini AI"
)


# ==========================================
# 4. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("📊 Sales Dashboard")

    st.write(
        "Monitor your customer leads, sales pipeline and AI insights."
    )

    leads = get_leads()

    if leads:

        df = pd.DataFrame(leads)

        total = len(df)

        hot = (
            int(df["temperature"].eq("Hot").sum())
            if "temperature" in df.columns else 0
        )

        warm = (
            int(df["temperature"].eq("Warm").sum())
            if "temperature" in df.columns else 0
        )

        cold = (
            int(df["temperature"].eq("Cold").sum())
            if "temperature" in df.columns else 0
        )

        won = (
            int(df["status"].eq("Won").sum())
            if "status" in df.columns else 0
        )

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric("Total Leads", total)
        col2.metric("🔥 Hot Leads", hot)
        col3.metric("🟡 Warm Leads", warm)
        col4.metric("❄️ Cold Leads", cold)
        col5.metric("🏆 Won Leads", won)

        st.markdown("---")

        left, right = st.columns(2)

        with left:

            st.subheader("Lead Temperature")

            temperature_data = pd.DataFrame({
                "Temperature": ["Hot", "Warm", "Cold"],
                "Count": [hot, warm, cold]
            })

            fig = px.pie(
                temperature_data,
                names="Temperature",
                values="Count",
                hole=0.45
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with right:

            st.subheader("Lead Status")

            if "status" in df.columns:

                status_data = (
                    df["status"]
                    .fillna("Unknown")
                    .value_counts()
                    .reset_index()
                )

                status_data.columns = ["Status", "Count"]

                fig = px.bar(
                    status_data,
                    x="Status",
                    y="Count",
                    text="Count"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        st.markdown("---")

        st.subheader("Recent Lead Records")

        display_columns = [
            column for column in [
                "id",
                "name",
                "email",
                "company",
                "budget",
                "status",
                "lead_score",
                "temperature"
            ]
            if column in df.columns
        ]

        st.dataframe(
            df[display_columns],
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇️ Export Leads as CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="leads_export.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No leads found. Add your first customer to get started."
        )


# ==========================================
# 5. MANAGE AND EDIT LEADS
# ==========================================

elif page == "Manage Leads":

    st.title("👥 Lead Management")

    st.write("View, update and manage your customer records.")

    leads = get_leads()

    if leads:

        df = pd.DataFrame(leads)

        st.subheader("All Customers")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        st.subheader("Edit Customer Details")

        lead_options = {
            f"{lead['name']} (ID: {lead['id']})": lead
            for lead in leads
        }

        selected_name = st.selectbox(
            "Select customer",
            list(lead_options.keys())
        )

        selected_lead = lead_options[selected_name]

        selected_id = selected_lead["id"]

        status_options = [
            "New",
            "Contacted",
            "Qualified",
            "Proposal Sent",
            "Negotiation",
            "Won",
            "Lost"
        ]

        current_status = selected_lead.get("status") or "New"

        if current_status not in status_options:
            status_options.append(current_status)

        with st.form(f"edit_lead_{selected_id}"):

            name = st.text_input(
                "Customer Name",
                value=selected_lead.get("name") or ""
            )

            email = st.text_input(
                "Email",
                value=selected_lead.get("email") or ""
            )

            phone = st.text_input(
                "Phone",
                value=selected_lead.get("phone") or ""
            )

            company = st.text_input(
                "Company",
                value=selected_lead.get("company") or ""
            )

            requirement = st.text_area(
                "Requirement",
                value=selected_lead.get("requirement") or ""
            )

            budget = st.number_input(
                "Budget (INR)",
                min_value=0.0,
                value=float(selected_lead.get("budget") or 0),
                step=10000.0
            )

            status_value = st.selectbox(
                "Lead Status",
                status_options,
                index=status_options.index(current_status)
            )

            save = st.form_submit_button("💾 Save Changes")

            if save:

                if not name.strip() or not email.strip():

                    st.error("Name and email are required.")

                else:

                    update_data = {
                        "name": name.strip(),
                        "email": email.strip(),
                        "phone": phone or None,
                        "company": company or None,
                        "requirement": requirement or None,
                        "budget": budget,
                        "status": status_value
                    }

                    try:

                        update_lead(
                            selected_id,
                            update_data
                        )

                        st.success(
                            "Customer details updated successfully!"
                        )

                        st.rerun()

                    except requests.RequestException as e:
                        show_api_error(e)

        st.markdown("---")

        st.subheader("Delete Customer")

        confirm_delete = st.checkbox(
            f"I confirm deletion of {selected_lead['name']}"
        )

        if st.button(
            "🗑️ Delete Selected Lead",
            disabled=not confirm_delete
        ):

            try:

                delete_lead(selected_id)

                st.success("Customer deleted successfully!")

                st.rerun()

            except requests.RequestException as e:
                show_api_error(e)

    else:

        st.info("No leads available.")


# ==========================================
# 6. ADD NEW LEAD
# ==========================================

elif page == "Add Lead":

    st.title("➕ Add New Lead")

    st.write("Register a new potential customer.")

    with st.form("lead_form"):

        name = st.text_input("Customer Name")

        email = st.text_input("Email")

        phone = st.text_input("Phone")

        company = st.text_input("Company")

        requirement = st.text_area(
            "Customer Requirement"
        )

        budget = st.number_input(
            "Budget (INR)",
            min_value=0.0,
            step=10000.0
        )

        source = st.selectbox(
            "Lead Source",
            [
                "Website",
                "Referral",
                "Social Media",
                "Advertisement",
                "Other"
            ]
        )

        submitted = st.form_submit_button("Create Lead")

        if submitted:

            if not name.strip() or not email.strip():

                st.error("Customer name and email are required.")

            else:

                lead_data = {
                    "name": name.strip(),
                    "email": email.strip(),
                    "phone": phone or None,
                    "company": company or None,
                    "requirement": requirement or None,
                    "budget": budget,
                    "source": source,
                    "status": "New"
                }

                try:

                    result = create_lead(lead_data)

                    st.success(
                        f"Lead created successfully! ID: {result['id']}"
                    )

                except requests.RequestException as e:
                    show_api_error(e)


# ==========================================
# 7. CUSTOMER INTERACTION MANAGEMENT
# ==========================================

elif page == "Interactions":

    st.title("💬 Customer Interaction Management")

    st.write(
        "Record and review customer calls, emails, "
        "WhatsApp messages and meetings."
    )

    leads = get_leads()

    if leads:

        lead_options = {
            f"{lead['name']} (ID: {lead['id']})": lead["id"]
            for lead in leads
        }

        selected_customer = st.selectbox(
            "Select Customer",
            list(lead_options.keys())
        )

        lead_id = lead_options[selected_customer]

        st.markdown("---")

        st.subheader("➕ Add New Interaction")

        with st.form("interaction_form"):

            interaction_type = st.selectbox(
                "Interaction Type",
                [
                    "Call",
                    "Email",
                    "WhatsApp",
                    "Meeting",
                    "Other"
                ]
            )

            content = st.text_area(
                "Conversation Details",
                placeholder=(
                    "Example: Customer asked about pricing "
                    "and requested a product demonstration."
                ),
                height=150
            )

            submitted = st.form_submit_button(
                "Save Interaction"
            )

            if submitted:

                if not content.strip():

                    st.error("Please enter interaction details.")

                else:

                    interaction_data = {
                        "interaction_type": interaction_type,
                        "content": content.strip()
                    }

                    try:

                        add_interaction(
                            lead_id,
                            interaction_data
                        )

                        st.success(
                            "Customer interaction saved successfully!"
                        )

                        st.rerun()

                    except requests.RequestException as e:
                        show_api_error(e)

        st.markdown("---")

        st.subheader("📜 Previous Conversations")

        try:

            interactions = get_interactions(lead_id)

            if interactions:

                for item in interactions:

                    with st.container(border=True):

                        st.markdown(
                            f"**{item['interaction_type']}**"
                        )

                        st.write(item["content"])

                        st.caption(
                            f"Recorded: {item.get('created_at', 'N/A')}"
                        )

            else:

                st.info(
                    "No interactions recorded for this customer yet."
                )

        except requests.RequestException as e:
            show_api_error(e)

    else:

        st.info(
            "Create a customer lead before adding interactions."
        )


# ==========================================
# 8. AI ASSISTANT
# ==========================================

elif page == "AI Assistant":

    st.title("🤖 AI Sales Assistant")

    st.write(
        "Use Gemini AI to analyze customers and generate "
        "personalized sales recommendations."
    )

    leads = get_leads()

    if leads:

        lead_options = {
            f"{lead['name']} (ID: {lead['id']})": lead["id"]
            for lead in leads
        }

        selected_lead = st.selectbox(
            "Select Customer",
            list(lead_options.keys())
        )

        lead_id = lead_options[selected_lead]

        st.markdown("---")

        st.subheader("🔥 AI Lead Scoring")

        if st.button("Analyze Lead", key="analyze_lead"):

            try:

                with st.spinner(
                    "Gemini is analyzing customer information..."
                ):

                    result = score_lead(lead_id)

                st.success("Lead analysis completed!")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Lead Score",
                    result["lead_score"]
                )

                col2.metric(
                    "Temperature",
                    result["temperature"]
                )

                st.write(
                    "**Purchase Intent:**",
                    result["purchase_intent"]
                )

                st.write(
                    "**Reason:**",
                    result["reason"]
                )

                st.write(
                    "**Recommended Action:**",
                    result["recommended_action"]
                )

            except requests.RequestException as e:
                show_api_error(e)

        st.markdown("---")

        st.subheader("📝 Conversation Summary")

        if st.button(
            "Summarize Conversation",
            key="summarize_conversation"
        ):

            try:

                with st.spinner(
                    "Gemini is summarizing the conversation..."
                ):

                    result = get_summary(lead_id)

                st.success("Summary generated!")

                st.write(result["summary"])

            except requests.RequestException as e:
                show_api_error(e)

        st.markdown("---")

        st.subheader("✉️ Personalized Follow-up")

        if st.button(
            "Generate Follow-up",
            key="generate_followup"
        ):

            try:

                with st.spinner(
                    "Generating personalized follow-up..."
                ):

                    result = get_followup(lead_id)

                st.success("Follow-up message generated!")

                st.text_area(
                    "Review and copy your message",
                    value=result["followup_message"],
                    height=200,
                    key=f"followup_{lead_id}"
                )

            except requests.RequestException as e:
                show_api_error(e)

    else:

        st.info(
            "Add a lead first to use the AI assistant."
        )


# ==========================================
# 9. CSV IMPORT
# ==========================================

elif page == "Import CSV":

    st.title("📁 Import Leads from CSV")

    st.write(
        "Upload a CSV file to import multiple customer records."
    )

    uploaded_file = st.file_uploader(
        "Upload your CSV file",
        type=["csv"]
    )

    if uploaded_file:

        try:

            df = pd.read_csv(uploaded_file)

            st.subheader("CSV Preview")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.info(
                "Required columns: name and email. "
                "Optional columns: phone, company, requirement, "
                "budget, source and status."
            )

            if st.button("Import Leads"):

                required_columns = ["name", "email"]

                missing_columns = [
                    column for column in required_columns
                    if column not in df.columns
                ]

                if missing_columns:

                    st.error(
                        f"Missing required columns: {missing_columns}"
                    )

                elif df.empty:

                    st.warning("The CSV file contains no records.")

                else:

                    imported = 0
                    failed = 0

                    progress = st.progress(0)

                    for index, row in df.iterrows():

                        lead_data = {}

                        for column in [
                            "name",
                            "email",
                            "phone",
                            "company",
                            "requirement",
                            "budget",
                            "source",
                            "status"
                        ]:

                            if column in df.columns:

                                value = row[column]

                                if pd.isna(value):
                                    value = None

                                lead_data[column] = value

                        lead_data["name"] = str(
                            lead_data.get("name") or ""
                        ).strip()

                        lead_data["email"] = str(
                            lead_data.get("email") or ""
                        ).strip()

                        lead_data.setdefault("source", "CSV Import")
                        lead_data.setdefault("status", "New")

                        if lead_data.get("budget") is None:
                            lead_data["budget"] = 0

                        try:

                            lead_data["budget"] = float(
                                lead_data["budget"]
                            )

                            if (
                                not lead_data["name"]
                                or not lead_data["email"]
                            ):
                                raise ValueError(
                                    "Name and email are required."
                                )

                            create_lead(lead_data)

                            imported += 1

                        except Exception:
                            failed += 1

                        progress.progress(
                            (index + 1) / len(df)
                        )

                    st.success(
                        f"Successfully imported: {imported}"
                    )

                    if failed:
                        st.warning(
                            f"Failed records: {failed}. "
                            "Check email formats, duplicate emails "
                            "and other field values."
                        )

                    if imported:
                        st.rerun()

        except Exception as e:

            st.error(f"Unable to read CSV file: {e}")


# ==========================================
# 10. FOOTER
# ==========================================

st.sidebar.markdown("---")

st.sidebar.caption(
    "AI Lead Management Assistant | Built with Python and Gemini AI"
)

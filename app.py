import streamlit as st

from research_agent import create_research_agent


# Page configuration
st.set_page_config(

    page_title="AI Research Agent",

    page_icon="🔬",

    layout="wide"

)


# Application title
st.title("🔬 AI Research Agent")

st.markdown(
    """
    ### Your Personal AI Research Assistant

    Enter any research topic and let AI investigate,
    analyze information, and generate a comprehensive report.
    """
)


# Sidebar
with st.sidebar:

    st.header("About")

    st.write(
        """
        This application uses:

        - CrewAI
        - Groq GPT-OSS 120B
        - DuckDuckGo Search
        - Streamlit

        The AI agent searches the internet
        and generates research reports.
        """
    )

    st.divider()

    st.caption("AI Research Agent | Built with CrewAI")


# Main interface
st.subheader("Enter Your Research Topic")


topic = st.text_area(

    "What would you like to research?",

    placeholder="Example: Impact of Artificial Intelligence on Education",

    height=120

)


# Generate report button
if st.button("🚀 Generate Research Report", use_container_width=True):

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        try:

            # Show progress
            with st.spinner(
                "Research agent is searching and analyzing information..."
            ):

                report = create_research_agent(topic)

            # Display report
            st.success("Research report generated successfully!")

            st.divider()

            st.subheader("📄 Research Report")

            st.markdown(report)

            # Download report
            st.download_button(

                label="⬇️ Download Research Report",

                data=report,

                file_name="research_report.md",

                mime="text/markdown",

                use_container_width=True

            )

        except Exception as e:

            st.error(f"An error occurred: {str(e)}")

            st.info(
                "Please check your API key and try again."
            )

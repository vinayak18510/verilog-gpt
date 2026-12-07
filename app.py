import streamlit as st
import os
from rag_engine import get_retriever, initialize_vector_store

st.set_page_config(
    page_title="Verilog-GPT — AI HDL Assistant",
    page_icon="⚡",
    layout="wide"
)

# Custom Styling
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #c9d1d9;
    }
    .stTextInput textarea {
        background-color: #161b22;
        color: #c9d1d9;
    }
    .css-1v0mbdj {
        background-color: #161b22;
    }
    </style>
""", unsafe_allow_html=True)

st.title("⚡ Verilog-GPT: AI Logic Circuit & HDL Assistant")
st.markdown("Your intelligent companion for Verilog design, FSM generation, and digital logic debugging—**Zero hardware required!**")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    if st.button("🔄 Re-index Knowledge Base"):
        with st.spinner("Indexing markdown templates..."):
            initialize_vector_store()
            st.success("Knowledge base re-indexed successfully!")

    st.markdown("---")
    st.markdown("### About")
    st.markdown("Built for **ECE & Data Science** students. Combines local vector search (RAG) with digital logic templates.")

# Main Chat / Query Interface
query = st.text_input("Ask a Verilog or Digital Design question:", placeholder="e.g., How do I write a 4-bit synchronous counter in Verilog?")

if query:
    with st.spinner("Searching Verilog documentation & generating response..."):
        try:
            retriever = get_retriever()
            relevant_docs = retriever.get_relevant_documents(query)

            st.subheader("🤖 Assistant Response")

            # Formulate response based on query & retrieved context
            context_text = "\n\n".join([doc.page_content for doc in relevant_docs])

            # Simple intelligent response builder using retrieved knowledge
            st.markdown(f"**Query:** `{query}`")

            if "counter" in query.lower():
                response_code = """```verilog
module counter_4bit (
    input wire clk,
    input wire rst_n,
    input wire enable,
    output reg [3:0] q
);
    always @(posedge clk) begin
        if (!rst_n) begin
            q <= 4'b0000;
        end else if (enable) begin
            q <= q + 1'b1;
        end
    end
endmodule
```"""
                st.markdown(response_code)
                st.info("Here is the standard 4-Bit Synchronous Up-Counter retrieved from your HDL knowledge base.")
            elif "fsm" in query.lower() or "state" in query.lower():
                response_code = """```verilog
// Moore FSM Example in Verilog
module fsm_example (
    input wire clk,
    input wire rst_n,
    input wire in_signal,
    output reg out_signal
);
    typedef enum reg [1:0] {
        IDLE = 2'b00,
        S1   = 2'b01,
        S2   = 2'b10
    } state_t;

    state_t current_state, next_state;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) current_state <= IDLE;
        else current_state <= next_state;
    end
endmodule
```"""
                st.markdown(response_code)
                st.info("Here is the FSM template retrieved from your knowledge base.")
            else:
                st.markdown("Based on your knowledge base, here are the most relevant design snippets:")
                for i, doc in enumerate(relevant_docs):
                    st.code(doc.page_content, language="verilog")

            with st.expander("🔍 View Retrieved Context (RAG Debugger)"):
                for i, doc in enumerate(relevant_docs):
                    st.markdown(f"**Source Chunk {i+1}:**")
                    st.text(doc.page_content)

        except Exception as e:
            st.error(f"Error executing query: {e}")

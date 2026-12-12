
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Professional Dashboard Layout Setup
st.set_page_config(
    page_title="Venture-Grade Earbuds Analytics Suite",
    layout="wide"
)

# Custom UI Styling
st.markdown("""
    <style>
    .metric-card {
        background-color: #1e293b;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #3b82f6;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📊 Venture-Grade Product Market-Fit & Price Optimization Suite")
st.markdown("### *Advanced Analytics Engine for Wireless Earbuds Startup Launch*")
st.markdown("---")

# ==========================================
# 1. DATA INGESTION & ADVANCED PIPELINE
# ==========================================

st.subheader("📁 Step 1: Ingest Survey Matrix")

uploaded_file = st.file_uploader(
    "Upload Google Form Export (CSV or XLSX)",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    try:
        if uploaded_file.name.endswith('.xlsx'):
            try:
                df = pd.read_excel(uploaded_file, engine='openpyxl')
            except ImportError:
                df = pd.read_excel(uploaded_file)
        else:
            df = pd.read_csv(uploaded_file)

        # Data Normalization
        column_mapping = {
            df.columns[1]: "Age Group",
            df.columns[2]: "Budget Range",
            df.columns[3]: "Premium Pay Intent"
        }

        df = df.rename(columns=column_mapping)

        # Budget Mapping
        def budget_to_numeric(val):
            val = str(val).lower().strip()

            if "under 1000" in val:
                return 800
            elif "1000-3000" in val:
                return 2000
            elif "3000-5000" in val:
                return 4000
            else:
                return 1500

        # Premium Intent Mapping
        def intent_to_weight(val):
            val = str(val).lower().strip()

            if "yes" in val:
                return 1.0
            elif "only if" in val or "maybe" in val:
                return 0.5
            else:
                return 0.1

        df["Numeric Budget"] = df["Budget Range"].apply(
            budget_to_numeric
        )

        df["Intent Score"] = df["Premium Pay Intent"].apply(
            intent_to_weight
        )

        df_survey = df

        st.success("🎯 Advanced Data Ingestion Pipeline Active: Matrix Loaded Perfectly.")

    except Exception as e:
        st.error(f"Pipeline Error: {e}")
        df_survey = pd.DataFrame()

else:
    df_survey = pd.DataFrame()
    st.warning("📥 Awaiting Data Ingestion Pipeline Trigger via File Upload.")

st.markdown("---")

# ==========================================
# 2. CORE ANALYTICS ENGINE & ECONOMETRICS
# ==========================================

if not df_survey.empty:

    # Sidebar Inputs
    st.sidebar.header("🛠️ Venture Capital Simulation Inputs")

    base_variable_cost = st.sidebar.slider(
        "Base BOM / Variable Cost per Unit (₹)",
        min_value=300,
        max_value=5000,
        value=900,
        step=50
    )

    fixed_costs = st.sidebar.number_input(
        "Total Operational Fixed Costs (₹)",
        min_value=10000,
        max_value=2000000,
        value=250000,
        step=25000
    )

    target_market_size = st.sidebar.number_input(
        "Total Addressable Market (TAM Shares)",
        min_value=1000,
        max_value=100000,
        value=10000,
        step=1000
    )

    # Statistical Descriptives
    total_responses = len(df_survey)

    avg_market_budget = df_survey["Numeric Budget"].mean()
    median_market_budget = df_survey["Numeric Budget"].median()

    market_premium_affinity = (
        df_survey["Intent Score"].mean() * 100
    )

    # ==========================================
    # PRICE ELASTICITY ENGINE
    # ==========================================

    simulated_prices = np.arange(500, 7500, 100)

    revenue_curve = []
    profit_curve = []
    demand_curve = []

    for p in simulated_prices:

        purchasing_power_ratio = (
            df_survey["Numeric Budget"].apply(
                lambda b: 1.0 if b >= p
                else np.exp((b - p) / 800)
            )
        )

        combined_demand_prob = (
            purchasing_power_ratio * df_survey["Intent Score"]
        )

        estimated_conversion_rate = combined_demand_prob.mean()

        projected_demand_volume = int(
            target_market_size * estimated_conversion_rate
        )

        sim_margin = p - base_variable_cost

        sim_revenue = projected_demand_volume * p

        sim_profit = (
            sim_margin * projected_demand_volume
        ) - fixed_costs

        demand_curve.append(projected_demand_volume)
        revenue_curve.append(sim_revenue)
        profit_curve.append(sim_profit)

    # Optimal Price
    max_profit_idx = np.argmax(profit_curve)

    optimal_price = simulated_prices[max_profit_idx]
    optimal_volume = demand_curve[max_profit_idx]
    max_projected_profit = profit_curve[max_profit_idx]

    optimal_margin = optimal_price - base_variable_cost

    if optimal_margin > 0:
        optimal_bep = int(
            np.ceil(fixed_costs / optimal_margin)
        )
    else:
        optimal_bep = float('inf')

    # Strategic Scoring Matrix
    market_fit_factor = max(
        0,
        100 - abs(
            (optimal_price - avg_market_budget)
            / avg_market_budget
        ) * 100
    )

    financial_viability_factor = (
        100 if max_projected_profit > 0 else 0
    )

    margin_health_factor = min(
        100,
        int((optimal_margin / optimal_price) * 200)
    )

    final_score = int(
        (market_fit_factor * 0.4)
        + (financial_viability_factor * 0.4)
        + (margin_health_factor * 0.2)
    )

    # ==========================================
    # 3. INDUSTRY KPI METRICS
    # ==========================================

    st.subheader("💡 Algorithmic Optimization Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Suggested Optimal Price (₹)",
            value=f"₹{optimal_price:,}",
            delta=f"Market Mean: ₹{avg_market_budget:,.0f}"
        )

    with col2:
        st.metric(
            label="Projected Demand Volume",
            value=f"{optimal_volume:,} Units",
            delta=f"Conversion Rate: {(optimal_volume / target_market_size) * 100:.1f}%"
        )

    with col3:
        st.metric(
            label="Max Optimized Profit Potential",
            value=f"₹{max_projected_profit:,.0f}",
            delta="Profitable Model" if max_projected_profit > 0 else "High Burn Risk",
            delta_color="normal" if max_projected_profit > 0 else "inverse"
        )

    with col4:
        st.metric(
            label="Strategic Fit Score",
            value=f"{final_score}/100"
        )

    st.markdown("---")

    # ==========================================
    # 4. DATA VISUALIZATION
    # ==========================================

    left_chart_col, right_chart_col = st.columns([1.2, 0.8])

    with left_chart_col:

        st.subheader("📈 Pricing Elasticity & Revenue Curves Simulation")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=simulated_prices,
                y=revenue_curve,
                name="Simulated Revenue",
                line=dict(color='#10b981', width=3)
            )
        )

        fig.add_trace(
            go.Scatter(
                x=simulated_prices,
                y=profit_curve,
                name="Net Profit/Loss Curve",
                line=dict(color='#3b82f6', width=3)
            )
        )

        fig.add_vline(
            x=optimal_price,
            line_dash="dash",
            line_color="#ef4444",
            annotation_text=f"Sweet Spot: ₹{optimal_price}",
            annotation_position="top left"
        )

        fig.update_layout(
            title="Econometric Optimization Curve (Profit vs Price Points)",
            xaxis_title="Retail Price Point (₹)",
            yaxis_title="Financial Scale Value (₹)",
            template="plotly_dark",
            legend=dict(
                yanchor="top",
                y=0.99,
                xanchor="left",
                x=0.01
            )
        )

        st.plotly_chart(fig, use_container_width=True)

    with right_chart_col:

        st.subheader("🎯 Age-Cohort vs Budget Segmentation Matrix")

        cohort_summary = (
            df_survey.groupby(["Age Group", "Budget Range"])
            ["Numeric Budget"]
            .count()
            .reset_index(name="Count")
        )

        fig_heat = px.bar(
            cohort_summary,
            x="Age Group",
            y="Count",
            color="Budget Range",
            title="High-Value Customer Cohorts Distribution",
            barmode="stack",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )

        fig_heat.update_layout(
            template="plotly_dark",
            xaxis_title="Demographic Group",
            yaxis_title="Sample Density"
        )

        st.plotly_chart(fig_heat, use_container_width=True)

    # ==========================================
    # 5. EXECUTIVE SUMMARY
    # ==========================================

    st.markdown("---")
    st.subheader("📋 VC Executive Advisory Summary")

    summary_col1, summary_col2 = st.columns(2)

    with summary_col1:

        st.markdown("#### **Strategic Action Blueprint:**")

        if final_score >= 75:
            st.success(
                "🟢 RECOMMENDATION: STRATEGIC ACQUISITION / "
                "AGGRESSIVE LAUNCH. Data shows resilient margin "
                "structures and demographic market fit."
            )

        elif final_score >= 50:
            st.warning(
                "⚠️ RECOMMENDATION: CONTROLLED BETA LAUNCH. "
                "Pricing optimization requires targeted customer "
                "onboarding due to localized budget compression."
            )

        else:
            st.error(
                "🔴 RECOMMENDATION: PIVOT MODEL. Customer demand "
                "is highly elastic; unit economic margin curves "
                "cannot absorb fixed overhead burn rates."
            )

    with summary_col2:

        st.markdown("#### **Data Pipeline Diagnostic Inferences:**")

        st.write(
            f"• **Statistical Sample Size:** {total_responses} entries verified."
        )

        st.write(
            f"• **Market Budget Skewness:** Median Target Price at "
            f"₹{median_market_budget:,.2f} versus Mean at "
            f"₹{avg_market_budget:,.2f}."
        )

        st.write(
            f"• **Premium Brand Affinity Index:** "
            f"{market_premium_affinity:.2f}% of cohorts show "
            f"premium-pay elasticity."
        )

        if optimal_bep != float('inf'):
            st.write(
                f"• **Optimized Operation Break-Even Milestone:** "
                f"{optimal_bep:,} units at ₹{optimal_price:,}/pc retail price."
            )

    # ==========================================
    # 6. UNDERLYING DATAFRAME
    # ==========================================

    st.markdown("---")
    st.subheader("⚙️ Underlying Analytical Computation Matrix")

    st.dataframe(df_survey, use_container_width=True)

else:
    st.info("Upload a valid survey file to start the analytics dashboard.")

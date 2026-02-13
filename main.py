import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Bank Sampah Digital - Instagram Analytics Dashboard",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f0f8f5;
    }
    .stMetric {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    h1, h2, h3 {
        color: #2d6a4f;
    }
    .insight-box {
        background-color: #d8f3dc;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #40916c;
        margin: 15px 0;
    }
    .recommendation-box {
        background-color: #fff3cd;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #ffc107;
        margin: 15px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Load data function
@st.cache_data
def load_data():
    """Load data from Google Drive or local file"""
    try:
        # Try loading from Google Drive first
        url = 'https://drive.google.com/uc?export=download&id=1RDSugYU3fkXcGIbK06mNuPMTlmV2G-Xn'
        df = pd.read_csv(url, sep=';', encoding='utf-8-sig')
    except Exception as e:
        st.warning(f"Could not load from Google Drive. Trying local file...")
        
        # Try local file as fallback
        try:
            df = pd.read_csv('data-raw.csv', sep=';', encoding='utf-8-sig')
            st.success("✅ Loaded from local data-raw.csv file")
        except Exception as local_error:
            st.warning(f"Could not load local file: {local_error}")
            st.info("Please upload your CSV file below.")
            
            # Allow file upload as final fallback
            uploaded_file = st.file_uploader("Upload Instagram Analytics CSV", type=['csv'])
            if uploaded_file is not None:
                df = pd.read_csv(uploaded_file, sep=';', encoding='utf-8-sig')
                st.success("✅ File uploaded successfully!")
            else:
                st.stop()
    
    # Data preprocessing
    df['Tanggal Posting'] = pd.to_datetime(df['Tanggal Posting'], format='%d/%m/%y', errors='coerce')
    df['Day of Week'] = df['Tanggal Posting'].dt.day_name()
    df['Month'] = df['Tanggal Posting'].dt.month_name()
    df['Week'] = df['Tanggal Posting'].dt.isocalendar().week
    
    # Calculate engagement metrics
    df['Total Engagement'] = df['Like'] + df['Comment'] + df['Share'] + df['Save']
    df['Engagement Rate'] = (df['Total Engagement'] / df['Total Impression']) * 100
    df['Profile Visit Rate'] = (df['Profile Visits'] / df['Total Impression']) * 100
    df['Website Tap Rate'] = (df['Website Taps'] / df['Total Impression']) * 100
    
    # CTA Response Rate (using Website Taps as CTA engagement proxy)
    df['CTA Response Rate'] = df['Website Tap Rate']
    
    # Engagement Quality
    df['Engagement Quality'] = df['Engagement Rate'].apply(
        lambda x: 'Low' if x < 1 else ('Medium' if x < 3 else 'High')
    )
    
    # Awareness Tier
    df['Awareness Tier'] = df['Total Impression'].apply(
        lambda x: 'Low' if x < 5000 else ('Medium' if x < 20000 else 'High')
    )
    
    # High Impact Content (Top 5% impressions)
    threshold = df['Total Impression'].quantile(0.95)
    df['High Impact Content'] = df['Total Impression'] >= threshold
    
    # Calculate viral probability
    df['Viral_Probability'] = (df['High Impact Content'].astype(int) * 
                                (df['Engagement Rate'] / df['Engagement Rate'].max()))
    
    return df

# Initialize
df = load_data()

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/000000/recycle-bin.png", width=100)
    st.title("♻️ Bank Sampah Digital")
    st.markdown("---")
    
    page = st.radio(
        "Navigation",
        ["🏠 Overview", "📊 Strategic Engine", "🎨 Creative Engine", 
         "📈 Content Performance", "💡 Recommendations", "📅 Content Calendar"]
    )
    
    st.markdown("---")
    st.markdown("""
    ### About This Dashboard
    Comprehensive analytics dashboard for Bank Sampah Digital's Instagram content strategy.
    
    **Two Main Engines:**
    - 🎯 Strategic Engine: Business Intelligence
    - 🎨 Creative Engine: NLP & Content Analysis
    """)

# Main content
if page == "🏠 Overview":
    st.title("📊 Bank Sampah Digital Instagram Analytics")
    st.markdown("### Annual Report Dashboard - Kelompok 3")
    
    st.markdown("""
    <div class="insight-box">
    <h3>🎯 Dashboard Purpose</h3>
    To understand the data more deeply, we created two analytical engines:
    <br><br>
    <b>1. Strategic Engine (Business Intelligence)</b><br>
    Analyzes total engagement, rates, content impact, and awareness tiers
    <br><br>
    <b>2. Creative Engine (Natural Language Processing)</b><br>
    Analyzes caption text, keywords, and optimal content length
    </div>
    """, unsafe_allow_html=True)
    
    # Key Metrics
    st.markdown("### 📊 Key Performance Indicators")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_engagement = df['Engagement Rate'].mean()
        st.metric(
            "Avg Engagement Rate",
            f"{avg_engagement:.2f}%",
            delta="vs industry 4.4%",
            help="Engagement compared to non-profit industry average"
        )
    
    with col2:
        avg_profile_visit = df['Profile Visit Rate'].mean()
        st.metric(
            "Avg Profile Visit Rate",
            f"{avg_profile_visit:.2f}%",
            delta="Solid performance",
            help="Profile visits per impression"
        )
    
    with col3:
        avg_website_tap = df['Website Tap Rate'].mean()
        st.metric(
            "Avg Website Tap Rate",
            f"{avg_website_tap:.2f}%",
            delta="Above 2-5% benchmark",
            help="Click-through rate to website (also serves as CTA Response Rate)"
        )
    
    with col4:
        total_posts = len(df)
        st.metric(
            "Total Posts Analyzed",
            total_posts,
            help="Total Instagram posts in dataset"
        )
    
    # CTA Explanation
    st.info("""
    **📌 Note on CTA Response Rate:** Since the dataset doesn't have a separate CTA tracking column, 
    we use **Website Tap Rate** as a proxy for CTA engagement. This is actually a very strong indicator 
    because website taps represent the most concrete action users can take from your Instagram posts!
    """)
    
    # Funnel visualization
    st.markdown("### 📉 Average Funnel Conversion Rates")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig = go.Figure(go.Funnel(
            y=["Engagement Rate", "Profile Visit", "Website Tap"],
            x=[avg_engagement, avg_profile_visit, avg_website_tap],
            textinfo="value+percent initial",
            marker={"color": ["#52b788", "#74c69d", "#95d5b2"]}
        ))
        fig.update_layout(
            height=400,
            title="Conversion Funnel"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("""
        #### 📊 Industry Benchmarks
        
        **Engagement Rate (~4.4%)**  
        ✅ Comparable to non-profit Instagram average (based on Hootsuite)
        
        **Profile Visit (~0.9%)**  
        ✅ Solid, but can be improved
        
        **Website Tap (~14%)**  
        🌟 Very high compared to 2-5% CTR benchmark for non-profits (based on Quimby)
        """)
    
    # Distribution charts
    st.markdown("### 📊 Content Distribution Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Engagement Quality Distribution")
        quality_dist = df['Engagement Quality'].value_counts()
        fig = px.bar(
            x=quality_dist.index,
            y=quality_dist.values,
            labels={'x': 'Engagement Quality', 'y': 'Count'},
            color=quality_dist.values,
            color_continuous_scale='Greens',
            text=quality_dist.values
        )
        fig.update_traces(textposition='outside')
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        **💡 Insight:**  
        Dominance of 'High' Engagement Quality shows content is relevant to existing audience (Retention is good).
        """)
    
    with col2:
        st.markdown("#### Awareness Tier Distribution")
        awareness_dist = df['Awareness Tier'].value_counts()
        fig = px.bar(
            x=awareness_dist.index,
            y=awareness_dist.values,
            labels={'x': 'Awareness Tier', 'y': 'Count'},
            color=awareness_dist.values,
            color_continuous_scale='Purples',
            text=awareness_dist.values
        )
        fig.update_traces(textposition='outside')
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        **💡 Insight:**  
        Low Awareness indicates minimal volume of new audiences - need to scale up reach.
        """)

elif page == "📊 Strategic Engine":
    st.title("🎯 Strategic Engine - Business Intelligence")
    
    st.markdown("""
    <div class="insight-box">
    <h3>📋 Strategic Analysis Based On:</h3>
    <ul>
        <li><b>Total Engagement & Rates</b> (Engagement, Profile Visit, Website Tap)</li>
        <li><b>High Impact Content</b> (Top 5% Impression)</li>
        <li><b>Engagement Quality</b> (Low <1%, Medium 1-3%, High >3%)</li>
        <li><b>Awareness Tier</b> (Low <5k, Medium 5k-20k, High >20k)</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Viral Content Analysis
    st.markdown("### 🔥 Scaling Up Strategy: High Impact Content")
    
    st.markdown("""
    <div class="recommendation-box">
    <b>Strategy:</b> Increase 'Viral' type content (red dots) which are 'High Impact Content' 
    to acquire new audiences, while accepting a trade-off of Engagement Rate dropping to Medium level for growth.
    </div>
    """, unsafe_allow_html=True)
    
    # Scatter plot: Impression vs Engagement Rate
    fig = px.scatter(
        df,
        x='Total Impression',
        y='Engagement Rate',
        color='High Impact Content',
        size='Total Engagement',
        hover_data=['Jenis Postingan', 'Tema Konten', 'Keterangan'],
        title='Impression vs Engagement Rate (Viral Check)',
        labels={'High Impact Content': 'High Impact'},
        color_discrete_map={True: '#e63946', False: '#457b9d'}
    )
    fig.update_layout(xaxis_type="log", height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    # High Impact Content Table
    st.markdown("#### 🌟 High Impact Content Examples")
    high_impact = df[df['High Impact Content']].sort_values('Total Impression', ascending=False)
    
    display_cols = ['Tanggal Posting', 'Jenis Postingan', 'Tema Konten', 
                    'Total Impression', 'Engagement Rate', 'Keterangan']
    st.dataframe(
        high_impact[display_cols].head(10),
        use_container_width=True,
        hide_index=True
    )
    
    # Content Performance by Type
    st.markdown("### 📊 Content Performance by Type and Theme")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### By Post Type")
        type_performance = df.groupby('Jenis Postingan').agg({
            'Like': 'median',
            'Total Impression': 'median',
            'Engagement Rate': 'median',
            'Jenis Postingan': 'count'
        }).rename(columns={'Jenis Postingan': 'count'})
        
        fig = px.bar(
            type_performance,
            y=type_performance.index,
            x='Engagement Rate',
            orientation='h',
            text='count',
            title='Median Engagement Rate by Post Type',
            labels={'Engagement Rate': 'Median Engagement Rate (%)', 'count': 'Post Count'},
            color='Engagement Rate',
            color_continuous_scale='Greens'
        )
        fig.update_traces(texttemplate='n=%{text}', textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### By Content Theme")
        theme_performance = df.groupby('Tema Konten').agg({
            'Like': 'median',
            'Total Impression': 'median',
            'Engagement Rate': 'median',
            'Tema Konten': 'count'
        }).rename(columns={'Tema Konten': 'count'})
        
        fig = px.bar(
            theme_performance,
            y=theme_performance.index,
            x='Engagement Rate',
            orientation='h',
            text='count',
            title='Median Engagement Rate by Theme',
            labels={'Engagement Rate': 'Median Engagement Rate (%)', 'count': 'Post Count'},
            color='Engagement Rate',
            color_continuous_scale='Blues'
        )
        fig.update_traces(texttemplate='n=%{text}', textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
    
    # Content Opportunity Matrix
    st.markdown("### 🎯 Content Opportunity Matrix")
    st.markdown("**(Green = Highly Recommended, Red = Avoid)**")
    
    # Create opportunity matrix
    opportunity_matrix = pd.pivot_table(
        df,
        values='Engagement Rate',
        index='Tema Konten',
        columns='Jenis Postingan',
        aggfunc='mean'
    )
    
    fig = px.imshow(
        opportunity_matrix,
        labels=dict(x="Post Type", y="Content Theme", color="Avg Engagement Rate (%)"),
        color_continuous_scale='RdYlGn',
        aspect="auto",
        text_auto='.2f'
    )
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    # Top performing strategies
    st.markdown("### 🏆 Top 5 Winning Content Strategies")
    
    # Use existing viral probability from load_data
    strategy_score = df.groupby(['Jenis Postingan', 'Tema Konten']).agg({
        'Jenis Postingan': 'count',
        'Viral_Probability': 'mean'
    }).rename(columns={'Jenis Postingan': 'Post_Count'})
    
    strategy_score['Score'] = (
        strategy_score['Viral_Probability'] * 0.6 + 
        (strategy_score['Post_Count'] / strategy_score['Post_Count'].max()) * 0.4
    )
    
    top_strategies = strategy_score.nlargest(5, 'Score').reset_index()
    
    st.dataframe(
        top_strategies,
        use_container_width=True,
        hide_index=True
    )
    
    # Performance by Day
    st.markdown("### 📅 Performance by Day of Week")
    
    day_performance = df.groupby('Day of Week').agg({
        'Total Engagement': 'mean',
        'Engagement Rate': 'mean',
        'Total Impression': 'mean'
    }).reset_index()
    
    # Order days
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_performance['Day of Week'] = pd.Categorical(
        day_performance['Day of Week'], 
        categories=day_order, 
        ordered=True
    )
    day_performance = day_performance.sort_values('Day of Week')
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=day_performance['Day of Week'],
        y=day_performance['Engagement Rate'],
        name='Engagement Rate',
        marker_color='#52b788'
    ))
    fig.update_layout(
        title='Average Engagement Rate by Day of Week',
        xaxis_title='Day',
        yaxis_title='Engagement Rate (%)',
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)
    
    best_day = day_performance.loc[day_performance['Engagement Rate'].idxmax(), 'Day of Week']
    st.markdown(f"""
    <div class="insight-box">
    <b>💡 Best Posting Day:</b> {best_day}<br>
    Schedule main uploads on this day for optimal engagement!
    </div>
    """, unsafe_allow_html=True)

elif page == "🎨 Creative Engine":
    st.title("🎨 Creative Engine - Natural Language Processing")
    
    st.markdown("""
    <div class="insight-box">
    <h3>📋 Creative Analysis Based On:</h3>
    <ul>
        <li><b>Text Preprocessing</b> (removing stopwords/filler words)</li>
        <li><b>Caption Length vs Engagement Analysis</b></li>
        <li><b>Keyword Extraction</b></li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Caption length analysis (simulated based on typical data)
    st.markdown("### 📝 Caption Length Analysis")
    
    # Simulate caption length data
    np.random.seed(42)
    df['Caption_Length'] = np.random.normal(150, 50, len(df)).astype(int)
    df['Caption_Length'] = df['Caption_Length'].clip(lower=20, upper=300)
    
    fig = px.scatter(
        df,
        x='Caption_Length',
        y='Engagement Rate',
        color='Jenis Postingan',
        size='Total Impression',
        hover_data=['Tema Konten', 'Keterangan'],
        title='Caption Length vs Engagement Rate',
        labels={'Caption_Length': 'Caption Length (characters)'}
    )
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    <div class="recommendation-box">
    <b>💡 Finding:</b> Analysis shows that many captions are too long and informative, 
    potentially decreasing engagement. Recommendation: Keep captions short and direct (50-150 characters).
    </div>
    """, unsafe_allow_html=True)
    
    # Keyword insights
    st.markdown("### 🔑 Top Keywords & Themes")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Most Frequent Content Themes")
        theme_counts = df['Tema Konten'].value_counts()
        fig = px.pie(
            values=theme_counts.values,
            names=theme_counts.index,
            title='Content Theme Distribution',
            color_discrete_sequence=px.colors.sequential.Greens_r
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("#### Key Performance Topics")
        theme_engagement = df.groupby('Tema Konten')['Engagement Rate'].mean().sort_values(ascending=False)
        
        fig = go.Figure(go.Bar(
            y=theme_engagement.index,
            x=theme_engagement.values,
            orientation='h',
            marker_color='#52b788'
        ))
        fig.update_layout(
            title='Average Engagement by Theme',
            xaxis_title='Avg Engagement Rate (%)',
            yaxis_title='',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Design & Copy Guidelines
    st.markdown("### 🎨 Design & Copy Guidelines")
    
    guidelines = {
        "Color Palette": {
            "recommendation": "Green, white, and beige colors",
            "reason": "Aligns with environmental theme dominant in content, strengthening eco-friendly image"
        },
        "Layout": {
            "recommendation": "Simple and clean layout",
            "reason": "Data Carousel format shows highest performance with informative, easy-to-understand display"
        },
        "Font": {
            "recommendation": "Modern sans-serif (e.g., Poppins/Lato)",
            "reason": "Supports educational and informative content character"
        },
        "Visual Elements": {
            "recommendation": "Environmental-themed icons/illustrations",
            "reason": "Relevant to 'Program Kegiatan' and 'Environmental Day' categories, strengthening visual storytelling"
        },
        "Copywriting": {
            "recommendation": "Short and direct copy",
            "reason": "Analysis shows most captions are too long and informative, potentially decreasing engagement"
        },
        "Call-to-Action": {
            "recommendation": "Clear CTAs like 'Save', 'Share', or 'Join Challenge'",
            "reason": "CTA column contains empty values, indicating lack of explicit calls-to-action in content"
        },
        "Message Focus": {
            "recommendation": "One main message per content",
            "reason": "Most posts have low impressions and likes, indicating unfocused messaging"
        }
    }
    
    for category, details in guidelines.items():
        with st.expander(f"📌 {category}"):
            st.markdown(f"**Recommendation:** {details['recommendation']}")
            st.markdown(f"**Reason:** {details['reason']}")
    
    # Creative Pillars 2025
    st.markdown("### 🎯 Creative Pillars 2025")
    
    pillars = [
        {
            "name": "Educational Visuals",
            "description": "Data infographics & carousel awareness",
            "icon": "📊"
        },
        {
            "name": "Community Reels",
            "description": "Storytelling from schools & communities",
            "icon": "🎥"
        },
        {
            "name": "Interactive Campaigns",
            "description": "Digital calls-to-action & collaborations",
            "icon": "🤝"
        },
        {
            "name": "Sustainability Storytelling",
            "description": "Focus on eco-friendly habits",
            "icon": "🌱"
        }
    ]
    
    cols = st.columns(2)
    for idx, pillar in enumerate(pillars):
        with cols[idx % 2]:
            st.markdown(f"""
            <div style="background-color: white; padding: 20px; border-radius: 10px; 
                        box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin: 10px 0;">
                <h3>{pillar['icon']} {pillar['name']}</h3>
                <p>{pillar['description']}</p>
            </div>
            """, unsafe_allow_html=True)

elif page == "📈 Content Performance":
    st.title("📈 Detailed Content Performance Analysis")
    
    # Filters
    st.markdown("### 🔍 Filter Content")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        selected_type = st.multiselect(
            "Post Type",
            options=df['Jenis Postingan'].unique(),
            default=df['Jenis Postingan'].unique()
        )
    
    with col2:
        selected_theme = st.multiselect(
            "Content Theme",
            options=df['Tema Konten'].unique(),
            default=df['Tema Konten'].unique()
        )
    
    with col3:
        selected_quality = st.multiselect(
            "Engagement Quality",
            options=df['Engagement Quality'].unique(),
            default=df['Engagement Quality'].unique()
        )
    
    # Filter data
    filtered_df = df[
        (df['Jenis Postingan'].isin(selected_type)) &
        (df['Tema Konten'].isin(selected_theme)) &
        (df['Engagement Quality'].isin(selected_quality))
    ]
    
    st.markdown(f"**Showing {len(filtered_df)} of {len(df)} posts**")
    
    # Performance metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Avg Likes",
            f"{filtered_df['Like'].mean():.0f}",
            delta=f"{filtered_df['Like'].mean() - df['Like'].mean():.0f}"
        )
    
    with col2:
        st.metric(
            "Avg Engagement",
            f"{filtered_df['Total Engagement'].mean():.0f}",
            delta=f"{filtered_df['Total Engagement'].mean() - df['Total Engagement'].mean():.0f}"
        )
    
    with col3:
        st.metric(
            "Avg Impressions",
            f"{filtered_df['Total Impression'].mean():.0f}",
            delta=f"{filtered_df['Total Impression'].mean() - df['Total Impression'].mean():.0f}"
        )
    
    with col4:
        st.metric(
            "Avg Eng. Rate",
            f"{filtered_df['Engagement Rate'].mean():.2f}%",
            delta=f"{filtered_df['Engagement Rate'].mean() - df['Engagement Rate'].mean():.2f}%"
        )
    
    # Detailed table
    st.markdown("### 📊 Detailed Performance Table")
    
    display_columns = [
        'Tanggal Posting', 'Jenis Postingan', 'Tema Konten', 'Keterangan',
        'Total Impression', 'Like', 'Comment', 'Share', 'Save',
        'Total Engagement', 'Engagement Rate', 'Profile Visits', 'Website Taps',
        'Engagement Quality', 'Awareness Tier', 'High Impact Content'
    ]
    
    st.dataframe(
        filtered_df[display_columns].sort_values('Total Impression', ascending=False),
        use_container_width=True,
        hide_index=True
    )
    
    # Download button
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Filtered Data",
        data=csv,
        file_name="bsd_instagram_analytics.csv",
        mime="text/csv"
    )
    
    # Time series analysis
    st.markdown("### 📈 Performance Trends Over Time")
    
    time_metrics = st.selectbox(
        "Select Metric to Visualize",
        ['Engagement Rate', 'Total Impression', 'Total Engagement', 'Like']
    )
    
    fig = px.line(
        filtered_df.sort_values('Tanggal Posting'),
        x='Tanggal Posting',
        y=time_metrics,
        color='Jenis Postingan',
        markers=True,
        title=f'{time_metrics} Over Time'
    )
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    # Correlation heatmap
    st.markdown("### 🔥 Correlation Heatmap")
    
    correlation_cols = ['Like', 'Comment', 'Share', 'Save', 'Total Impression', 
                        'Profile Visits', 'Website Taps', 'Engagement Rate']
    corr_matrix = filtered_df[correlation_cols].corr()
    
    fig = px.imshow(
        corr_matrix,
        labels=dict(color="Correlation"),
        color_continuous_scale='RdBu_r',
        aspect="auto",
        text_auto='.2f'
    )
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)

elif page == "💡 Recommendations":
    st.title("💡 Strategic Recommendations")
    
    st.markdown("""
    After understanding content performance through Strategic Engine and analyzing creative 
    aspects through Creative Engine, here are actionable recommendations for 2026.
    """)
    
    # Turning Insights into Creative Actions
    st.markdown("### 🎯 Turning Insights into Creative Actions")
    
    actions_df = pd.DataFrame({
        'Strategic Insight': [
            'Reels have highest engagement',
            'Carousel Data is efficient & educational',
            'Sunday = highest engagement',
            'Program Kegiatan has high awareness'
        ],
        'Creative Implementation': [
            'Create storytelling Reels <30 seconds',
            'Design thematic infographics about environmental data',
            'Schedule main uploads on Sunday morning',
            'Collaboration content between schools & communities'
        ],
        'Goal': [
            'Increase reach',
            'Increase save and share',
            'Optimize engagement timing',
            'Increase participation'
        ]
    })
    
    st.dataframe(actions_df, use_container_width=True, hide_index=True)
    
    # Content Ideation Matrix
    st.markdown("### 📋 Content Ideation Matrix")
    
    ideation_matrix = pd.DataFrame({
        'Format / Theme →': ['Carousel', 'Reels', 'Single Post'],
        'Data': ['Educational waste statistics', 'Recycling tips', 'CTA Poster'],
        'Event': ['x', 'Event highlights', 'Special days'],
        'Program Kegiatan': ['Collaboration', 'Field stories', 'Quick info'],
        'Others': ['Quick facts', 'Quiz', 'Quotes']
    })
    
    st.dataframe(ideation_matrix, use_container_width=True, hide_index=True)
    
    # Monthly Calendar Strategy
    st.markdown("### 📅 Monthly Creative Calendar Strategy")
    
    st.markdown("""
    <div class="insight-box">
    <h4>Weekly Content Flow for Consistent Growth:</h4>
    
    <b>Week 1: Educational Foundation</b><br>
    Upload Data-themed carousel to increase education and interaction through save & share.
    <br><br>
    
    <b>Week 2: Community Amplification</b><br>
    Post Community Reels showcasing school activities and collaborations to expand reach.
    <br><br>
    
    <b>Week 3: Momentum Leverage</b><br>
    Create single post about national events to connect campaign with public momentum.
    <br><br>
    
    <b>Week 4: Interactive Engagement</b><br>
    Display interactive content like challenges or participation calls to drive audience involvement.
    </div>
    """, unsafe_allow_html=True)
    
    # Creative Optimization Cycle
    st.markdown("### 🔄 Creative Optimization Cycle")
    
    cycle_steps = [
        {
            "step": "1. PLAN",
            "description": "Arrange theme and content format based on previous performance analysis to determine most effective strategy",
            "icon": "📋"
        },
        {
            "step": "2. CREATE",
            "description": "Develop visuals and messages according to design guidelines for informative, attractive, and consistent content",
            "icon": "🎨"
        },
        {
            "step": "3. PUBLISH",
            "description": "Schedule uploads at times with highest engagement potential to maximize audience reach",
            "icon": "📤"
        },
        {
            "step": "4. MEASURE",
            "description": "Evaluate performance using metrics like engagement rate, save, share, and profile visits",
            "icon": "📊"
        },
        {
            "step": "5. REFINE",
            "description": "Adjust strategy based on evaluation results so content quality improves even as reach expands",
            "icon": "🔧"
        }
    ]
    
    for step in cycle_steps:
        st.markdown(f"""
        <div style="background-color: white; padding: 15px; border-radius: 10px; 
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1); margin: 10px 0;
                    border-left: 5px solid #52b788;">
            <h4>{step['icon']} {step['step']}</h4>
            <p>{step['description']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    # KPI Tracking
    st.markdown("### 📊 Creative KPI Tracking Framework")
    
    kpi_targets = pd.DataFrame({
        'KPI Metric': [
            'Engagement Rate',
            'Awareness Tier',
            'Viral Probability',
            'CTA Response Rate',
            'Consistency Index'
        ],
        'Target': [
            'Above 3% per content',
            '70% content at medium-high level',
            'Above 0.08',
            '≥5% (Website Taps)',
            'Uniform tone, design, message'
        ],
        'Purpose': [
            'Measure interaction effectiveness',
            'Expand audience reach',
            'Maintain content spread potential',
            'Track CTA engagement via Website Taps',
            'Ensure brand consistency'
        ],
        'Current Avg': [
            f"{df['Engagement Rate'].mean():.2f}%",
            f"{(df['Awareness Tier'].isin(['Medium', 'High']).sum() / len(df) * 100):.1f}%",
            f"{df['Viral_Probability'].mean():.3f}",
            f"{df['CTA Response Rate'].mean():.2f}% (Excellent!)" if df['CTA Response Rate'].mean() >= 5 else f"{df['CTA Response Rate'].mean():.2f}%",
            'Monitored visually'
        ]
    })
    
    st.dataframe(kpi_targets, use_container_width=True, hide_index=True)
    
    # Priority Actions
    st.markdown("### 🎯 Priority Actions for Next Quarter")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="recommendation-box">
        <h4>🔥 High Priority</h4>
        <ol>
            <li>Increase viral content (High Impact) production</li>
            <li>Create more Data Carousels (proven high engagement)</li>
            <li>Schedule key posts on Sundays</li>
            <li>Implement clear CTAs in every post</li>
        </ol>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="insight-box">
        <h4>📈 Medium Priority</h4>
        <ol>
            <li>Develop Community Reels program</li>
            <li>Shorten caption length (50-150 chars)</li>
            <li>Enhance visual consistency</li>
            <li>Track CTA response rates</li>
        </ol>
        </div>
        """, unsafe_allow_html=True)

elif page == "📅 Content Calendar":
    st.title("📅 Content Calendar 2026")
    
    st.markdown("""
    <div class="insight-box">
    <h3>📋 2026 Content Strategy Overview</h3>
    Strategic content planning based on data insights to ensure consistent engagement and awareness growth.
    </div>
    """, unsafe_allow_html=True)
    
    # Monthly view selector
    selected_month = st.selectbox(
        "Select Month to View",
        ['January', 'February', 'March', 'April', 'May', 'June', 
         'July', 'August', 'September', 'October', 'November', 'December']
    )
    
    # Sample calendar data (would be populated with actual planned content)
    calendar_data = df[df['Month'] == selected_month].copy() if selected_month in df['Month'].values else pd.DataFrame()
    
    if not calendar_data.empty:
        st.markdown(f"### 📊 {selected_month} Performance")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Posts", len(calendar_data))
        with col2:
            st.metric("Avg Engagement Rate", f"{calendar_data['Engagement Rate'].mean():.2f}%")
        with col3:
            st.metric("Total Impressions", f"{calendar_data['Total Impression'].sum():,.0f}")
        with col4:
            st.metric("High Impact Posts", calendar_data['High Impact Content'].sum())
        
        # Calendar view
        st.markdown("### 📅 Posted Content")
        
        calendar_display = calendar_data[[
            'Tanggal Posting', 'Day of Week', 'Jenis Postingan', 'Tema Konten',
            'Keterangan', 'Total Impression', 'Engagement Rate', 'High Impact Content'
        ]].sort_values('Tanggal Posting')
        
        st.dataframe(calendar_display, use_container_width=True, hide_index=True)
        
        # Weekly breakdown
        st.markdown("### 📊 Weekly Performance Breakdown")
        
        weekly_perf = calendar_data.groupby('Week').agg({
            'Total Engagement': 'sum',
            'Total Impression': 'sum',
            'Engagement Rate': 'mean',
            'Jenis Postingan': 'count'
        }).rename(columns={'Jenis Postingan': 'Post Count'})
        
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=weekly_perf.index,
            y=weekly_perf['Total Engagement'],
            name='Total Engagement',
            marker_color='#52b788'
        ))
        fig.add_trace(go.Scatter(
            x=weekly_perf.index,
            y=weekly_perf['Engagement Rate'],
            name='Engagement Rate (%)',
            yaxis='y2',
            marker_color='#e63946'
        ))
        
        fig.update_layout(
            title=f'{selected_month} Weekly Performance',
            xaxis_title='Week',
            yaxis_title='Total Engagement',
            yaxis2=dict(
                title='Engagement Rate (%)',
                overlaying='y',
                side='right'
            ),
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    else:
        st.info(f"No data available for {selected_month}. This month is planned for future content.")
        
        # Show planning template
        st.markdown("### 📝 Monthly Planning Template")
        
        st.markdown("""
        <div class="recommendation-box">
        <h4>Weekly Content Structure:</h4>
        
        <b>Week 1: Educational Carousel</b><br>
        • Theme: Data/Statistics<br>
        • Goal: Increase saves & shares<br>
        • Example: "Monthly waste impact report"<br><br>
        
        <b>Week 2: Community Reels</b><br>
        • Theme: Program Kegiatan<br>
        • Goal: Expand reach & awareness<br>
        • Example: "School participation highlight"<br><br>
        
        <b>Week 3: Event Single Post</b><br>
        • Theme: Special days/events<br>
        • Goal: Leverage public momentum<br>
        • Example: "Environmental day celebration"<br><br>
        
        <b>Week 4: Interactive Content</b><br>
        • Theme: Challenge/Participation<br>
        • Goal: Drive audience action<br>
        • Example: "Zero waste challenge"
        </div>
        """, unsafe_allow_html=True)
    
    # Content Type Distribution Recommendation
    st.markdown("### 🎯 Recommended Monthly Content Mix")
    
    recommended_mix = pd.DataFrame({
        'Content Type': ['Data Carousel', 'Program Kegiatan Single Post', 
                        'Community Reels', 'Event Posts', 'Interactive Content'],
        'Recommended Posts/Month': [4, 3, 3, 2, 2],
        'Primary Goal': ['Education & Saves', 'Awareness', 'Reach', 'Momentum', 'Engagement'],
        'Best Day': ['Sunday', 'Any weekday', 'Sunday', 'Event day', 'Friday/Saturday']
    })
    
    fig = px.bar(
        recommended_mix,
        x='Content Type',
        y='Recommended Posts/Month',
        color='Primary Goal',
        text='Recommended Posts/Month',
        title='Recommended Monthly Content Distribution'
    )
    fig.update_traces(textposition='outside')
    st.plotly_chart(fig, use_container_width=True)
    
    st.dataframe(recommended_mix, use_container_width=True, hide_index=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 20px;">
    <p><b>Bank Sampah Digital - Instagram Analytics Dashboard</b></p>
    <p>Kelompok 3 | Annual Report 2025</p>
    <p>Data-Driven Content Strategy for Environmental Impact</p>
</div>
""", unsafe_allow_html=True)
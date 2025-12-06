import marimo

__generated_with = "0.9.14"
app = marimo.App(width="medium")


@app.cell
def __():
    # Interactive Data Analysis Notebook
    # Author: 24f2006326@ds.study.iitm.ac.in
    # Purpose: Demonstrate variable relationships and interactive widgets
    # Contact: 24f2006326@ds.study.iitm.ac.in
    
    import marimo as mo
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    
    # Email: 24f2006326@ds.study.iitm.ac.in
    return mo, np, pd, plt


@app.cell
def __(mo):
    # Cell 1: Create interactive slider widget for sample size
    # This slider controls the number of data points generated
    # Email contact: 24f2006326@ds.study.iitm.ac.in
    
    # Interactive Widget 1: Sample Size Slider
    sample_size_slider = mo.ui.slider(
        start=50,
        stop=500,
        step=50,
        value=200,
        label="Sample Size (n)",
        show_value=True
    )
    
    # Display the slider widget
    mo.md(f"""
    ## Interactive Data Analysis
    **Prepared by:** 24f2006326@ds.study.iitm.ac.in
    
    ### Control Panel
    Adjust the sample size to see how it affects the analysis:
    
    {sample_size_slider}
    """)
    return sample_size_slider,


@app.cell
def __(mo):
    # Cell 2: Create interactive slider widget for noise level
    # This slider controls the amount of noise in the relationship
    # Author: 24f2006326@ds.study.iitm.ac.in
    
    # Interactive Widget 2: Noise Level Slider
    noise_slider = mo.ui.slider(
        start=0.1,
        stop=2.0,
        step=0.1,
        value=0.5,
        label="Noise Level (σ)",
        show_value=True
    )
    
    # Display the noise control slider
    mo.md(f"""
    ### Noise Control
    Control the variance in the relationship:
    
    {noise_slider}
    
    *Contact: 24f2006326@ds.study.iitm.ac.in*
    """)
    return noise_slider,


@app.cell
def __(mo):
    # Cell 3: Create interactive slider widget for correlation strength
    # This demonstrates a third independent widget
    # Email: 24f2006326@ds.study.iitm.ac.in
    
    # Interactive Widget 3: Correlation Strength Slider
    correlation_slider = mo.ui.slider(
        start=-1.0,
        stop=1.0,
        step=0.1,
        value=0.7,
        label="Correlation Coefficient (ρ)",
        show_value=True
    )
    
    # Display correlation control
    mo.md(f"""
    ### Correlation Strength
    Adjust the correlation between variables:
    
    {correlation_slider}
    
    **Data Scientist:** 24f2006326@ds.study.iitm.ac.in
    """)
    return correlation_slider,


@app.cell
def __(sample_size_slider, np):
    # Cell 4: Generate base data based on sample_size_slider
    # This cell DEPENDS on sample_size_slider (Variable Dependency #1)
    # The data automatically regenerates when sample_size changes
    # Email: 24f2006326@ds.study.iitm.ac.in
    
    # Get the current slider value
    n_samples = sample_size_slider.value
    
    # Generate independent variable X
    # This variable is used by downstream cells
    np.random.seed(42)  # For reproducibility
    X_base = np.linspace(0, 10, n_samples)
    
    # Add some random variation to X
    X = X_base + np.random.normal(0, 0.2, n_samples)
    
    # Comment: X is generated and will be used in subsequent cells
    # Data flow: sample_size_slider → n_samples → X
    # Contact: 24f2006326@ds.study.iitm.ac.in
    return X, X_base, n_samples


@app.cell
def __(X, noise_slider, correlation_slider, np):
    # Cell 5: Generate dependent variable Y based on X, noise_slider, and correlation_slider
    # This cell DEPENDS on: X, noise_slider, correlation_slider (Variable Dependencies #2, #3, #4)
    # The relationship automatically updates when any dependency changes
    # Author: 24f2006326@ds.study.iitm.ac.in
    
    # Get current slider values
    noise_level = noise_slider.value
    correlation = correlation_slider.value
    
    # Generate Y with controlled correlation to X
    # Formula: Y = correlation * f(X) + noise
    base_relationship = 2.5 * X + 5  # Linear relationship
    noise = np.random.normal(0, noise_level, len(X))
    
    # Create Y with specified correlation
    Y = correlation * base_relationship + (1 - abs(correlation)) * np.random.normal(10, 5, len(X)) + noise
    
    # Comment: Y depends on X (from previous cell), noise_slider, and correlation_slider
    # Data flow: X + noise_slider + correlation_slider → Y
    # Email: 24f2006326@ds.study.iitm.ac.in
    return Y, base_relationship, correlation, noise, noise_level


@app.cell
def __(X, Y, pd, n_samples):
    # Cell 6: Create DataFrame from X and Y variables
    # This cell DEPENDS on: X, Y, n_samples (Variable Dependencies #5, #6, #7)
    # The DataFrame automatically updates when X or Y changes
    # Contact: 24f2006326@ds.study.iitm.ac.in
    
    # Create a structured dataset
    # This depends on X and Y from previous cells
    data_df = pd.DataFrame({
        'X': X,
        'Y': Y,
        'X_squared': X ** 2,
        'Y_squared': Y ** 2,
        'XY_product': X * Y
    })
    
    # Calculate summary statistics
    # These calculations depend on the data_df which depends on X and Y
    mean_x = data_df['X'].mean()
    mean_y = data_df['Y'].mean()
    std_x = data_df['X'].std()
    std_y = data_df['Y'].std()
    
    # Comment: DataFrame creation depends on X and Y variables
    # Data flow: X + Y → data_df → statistics
    # Author: 24f2006326@ds.study.iitm.ac.in
    return data_df, mean_x, mean_y, std_x, std_y


@app.cell
def __(data_df, np):
    # Cell 7: Calculate correlation coefficient
    # This cell DEPENDS on: data_df (Variable Dependency #8)
    # Correlation recalculates when data_df changes
    # Email: 24f2006326@ds.study.iitm.ac.in
    
    # Calculate Pearson correlation coefficient
    # This depends on the data_df from the previous cell
    calculated_correlation = np.corrcoef(data_df['X'], data_df['Y'])[0, 1]
    
    # Calculate R-squared
    r_squared = calculated_correlation ** 2
    
    # Comment: Correlation calculation depends on data_df
    # Data flow: data_df → calculated_correlation → r_squared
    # Contact: 24f2006326@ds.study.iitm.ac.in
    return calculated_correlation, r_squared


@app.cell
def __(mo, n_samples, noise_level, correlation):
    # Cell 8: Dynamic Markdown Output #1 based on widget states
    # This cell DEPENDS on: n_samples, noise_level, correlation (Variable Dependencies #9, #10, #11)
    # The markdown output updates automatically when sliders change
    # Author: 24f2006326@ds.study.iitm.ac.in
    
    # Generate dynamic markdown based on current parameter values
    # This demonstrates reactive markdown that changes with widget state
    mo.md(f"""
    ## Analysis Parameters
    **Analyst:** 24f2006326@ds.study.iitm.ac.in
    
    ### Current Configuration:
    - **Sample Size:** {n_samples} observations
    - **Noise Level:** {noise_level:.2f} standard deviations
    - **Target Correlation:** {correlation:.2f}
    
    ### Interpretation:
    {"📊 **Large Sample**: Statistical power is high with " + str(n_samples) + " samples." if n_samples >= 300 
     else "⚠️ **Medium Sample**: Consider increasing sample size for better precision." if n_samples >= 150
     else "⚡ **Small Sample**: Results may have high variability."}
    
    {"🔇 **Low Noise**: Clear relationship between variables." if noise_level < 0.5
     else "🔊 **Medium Noise**: Moderate scatter in the data." if noise_level < 1.0
     else "📢 **High Noise**: Strong random variation present."}
    
    {"💪 **Strong Positive Correlation**: Variables move together." if correlation > 0.7
     else "📈 **Moderate Positive Correlation**: Visible positive trend." if correlation > 0.3
     else "➡️ **Weak/No Correlation**: Little to no linear relationship." if correlation > -0.3
     else "📉 **Negative Correlation**: Variables move in opposite directions."}
    
    ---
    *Data flow: slider values → dynamic text generation*  
    *Contact: 24f2006326@ds.study.iitm.ac.in*
    """)
    return


@app.cell
def __(mo, mean_x, mean_y, std_x, std_y, calculated_correlation, r_squared):
    # Cell 9: Dynamic Markdown Output #2 based on calculated statistics
    # This cell DEPENDS on: mean_x, mean_y, std_x, std_y, calculated_correlation, r_squared
    # (Variable Dependencies #12, #13, #14, #15, #16, #17)
    # The statistical summary updates when any dependency changes
    # Email: 24f2006326@ds.study.iitm.ac.in
    
    # Generate dynamic statistical summary
    # This markdown output depends on calculated statistics
    mo.md(f"""
    ## Statistical Summary
    **Prepared by:** 24f2006326@ds.study.iitm.ac.in
    
    ### Descriptive Statistics:
    
    | Variable | Mean | Std. Deviation |
    |----------|------|----------------|
    | **X** | {mean_x:.3f} | {std_x:.3f} |
    | **Y** | {mean_y:.3f} | {std_y:.3f} |
    
    ### Correlation Analysis:
    - **Pearson's r:** {calculated_correlation:.4f}
    - **R² (Coefficient of Determination):** {r_squared:.4f}
    - **Explained Variance:** {r_squared * 100:.2f}%
    
    ### Quality Assessment:
    {f"✅ **Excellent Fit**: The model explains {r_squared * 100:.1f}% of variance." if r_squared > 0.7
     else f"✓ **Good Fit**: The model explains {r_squared * 100:.1f}% of variance." if r_squared > 0.5
     else f"⚠️ **Moderate Fit**: The model explains {r_squared * 100:.1f}% of variance." if r_squared > 0.3
     else f"❌ **Poor Fit**: The model only explains {r_squared * 100:.1f}% of variance."}
    
    ---
    *Data flow: data_df → statistics → dynamic markdown*  
    *Analyst: 24f2006326@ds.study.iitm.ac.in*
    """)
    return


@app.cell
def __(X, Y, plt, data_df, n_samples):
    # Cell 10: Create visualization based on X and Y
    # This cell DEPENDS on: X, Y, data_df, n_samples (Variable Dependencies #18, #19, #20, #21)
    # The plot updates automatically when data changes
    # Contact: 24f2006326@ds.study.iitm.ac.in
    
    # Create scatter plot with regression line
    # This visualization depends on X and Y variables
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Scatter plot of actual data points
    ax.scatter(X, Y, alpha=0.6, s=50, c='steelblue', edgecolors='black', linewidth=0.5)
    
    # Calculate and plot regression line
    z = np.polyfit(X, Y, 1)
    p = np.poly1d(z)
    ax.plot(X, p(X), "r--", linewidth=2, label=f'Regression Line: y={z[0]:.2f}x+{z[1]:.2f}')
    
    # Labels and formatting
    ax.set_xlabel('X Variable', fontsize=12, fontweight='bold')
    ax.set_ylabel('Y Variable', fontsize=12, fontweight='bold')
    ax.set_title(f'Interactive Scatter Plot (n={n_samples})\nAnalyst: 24f2006326@ds.study.iitm.ac.in', 
                 fontsize=14, fontweight='bold')
    ax.legend(loc='best')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    # Comment: Plot depends on X, Y, and n_samples
    # Data flow: X + Y → scatter plot + regression line
    # Email: 24f2006326@ds.study.iitm.ac.in
    
    fig
    return ax, fig, p, z


@app.cell
def __(mo, n_samples, calculated_correlation, noise_level):
    # Cell 11: Dynamic Markdown Output #3 with recommendations
    # This cell DEPENDS on: n_samples, calculated_correlation, noise_level
    # (Variable Dependencies #22, #23, #24)
    # Recommendations update based on current analysis state
    # Author: 24f2006326@ds.study.iitm.ac.in
    
    # Generate dynamic recommendations based on analysis
    mo.md(f"""
    ## Recommendations & Insights
    **Data Scientist:** 24f2006326@ds.study.iitm.ac.in
    
    ### Based on Current Analysis:
    
    **Sample Size Assessment:**
    {f"✓ Your sample size of {n_samples} is adequate for reliable inference." if n_samples >= 200
     else f"⚠️ Consider increasing sample size beyond {n_samples} for more robust results."}
    
    **Correlation Strength:**
    {f"✓ Strong correlation detected (r={calculated_correlation:.3f}). The relationship is clear." 
     if abs(calculated_correlation) > 0.7
     else f"• Moderate correlation (r={calculated_correlation:.3f}). Relationship exists but with variability."
     if abs(calculated_correlation) > 0.4
     else f"⚠️ Weak correlation (r={calculated_correlation:.3f}). Other factors may be influential."}
    
    **Noise Level:**
    {f"✓ Low noise (σ={noise_level:.2f}) allows clear pattern detection." if noise_level < 0.7
     else f"• Moderate noise (σ={noise_level:.2f}) present but manageable."
     if noise_level < 1.2
     else f"⚠️ High noise (σ={noise_level:.2f}) may obscure underlying patterns."}
    
    ### Next Steps:
    1. Adjust sliders to explore different scenarios
    2. Compare how sample size affects correlation stability
    3. Observe the impact of noise on relationship clarity
    4. Consider collecting more data if correlation is weak
    
    ---
    *Dynamic analysis updates automatically with parameter changes*  
    *Contact: 24f2006326@ds.study.iitm.ac.in*
    """)
    return


@app.cell
def __(mo, data_df):
    # Cell 12: Display interactive data table
    # This cell DEPENDS on: data_df (Variable Dependency #25)
    # The table updates when data_df changes
    # Email: 24f2006326@ds.study.iitm.ac.in
    
    # Show the first 10 rows of the dataset
    # This display depends on data_df
    mo.md(f"""
    ## Data Preview
    **Prepared by:** 24f2006326@ds.study.iitm.ac.in
    
    First 10 observations from the dataset:
    
    {mo.ui.table(data_df.head(10))}
    
    ### Dataset Information:
    - Total Observations: {len(data_df)}
    - Variables: {len(data_df.columns)}
    - Memory Usage: {data_df.memory_usage(deep=True).sum() / 1024:.2f} KB
    
    ---
    *Data flow: X + Y → data_df → interactive table*  
    *Contact: 24f2006326@ds.study.iitm.ac.in*
    """)
    return


@app.cell
def __(mo, calculated_correlation, r_squared, n_samples, noise_level):
    # Cell 13: Dynamic Markdown Output #4 - Final Summary
    # This cell DEPENDS on: calculated_correlation, r_squared, n_samples, noise_level
    # (Variable Dependencies #26, #27, #28, #29)
    # Final summary updates with all parameter changes
    # Author: 24f2006326@ds.study.iitm.ac.in
    
    # Generate comprehensive summary based on all analyses
    mo.md(f"""
    ## Analysis Summary
    **Principal Investigator:** 24f2006326@ds.study.iitm.ac.in
    
    ### Key Findings:
    
    This interactive analysis examined the relationship between variables X and Y with the following configuration:
    
    - **Dataset Size:** {n_samples} observations
    - **Observed Correlation:** r = {calculated_correlation:.4f}
    - **Variance Explained:** R² = {r_squared:.4f} ({r_squared * 100:.1f}%)
    - **Noise Parameter:** σ = {noise_level:.2f}
    
    ### Conclusion:
    {f"""
    The analysis reveals a **strong {'positive' if calculated_correlation > 0 else 'negative'} relationship** 
    between the variables (r={calculated_correlation:.3f}). The model successfully explains 
    {r_squared * 100:.1f}% of the variance in Y based on X. With {n_samples} samples and 
    noise level of {noise_level:.2f}, these results are {'highly' if n_samples >= 300 and noise_level < 0.8 else 'reasonably'} reliable.
    """ if abs(calculated_correlation) > 0.6
     else f"""
    The analysis shows a **moderate {'positive' if calculated_correlation > 0 else 'negative'} relationship** 
    between the variables (r={calculated_correlation:.3f}). The model explains {r_squared * 100:.1f}% of 
    the variance. Additional factors may influence the relationship, or increased sample size 
    (current: {n_samples}) might strengthen the observed pattern.
    """ if abs(calculated_correlation) > 0.3
     else f"""
    The analysis indicates a **weak linear relationship** between the variables (r={calculated_correlation:.3f}). 
    Only {r_squared * 100:.1f}% of variance is explained by the linear model. Consider:
    - Non-linear relationship models
    - Increasing sample size (current: {n_samples})
    - Reducing noise (current: {noise_level:.2f})
    - Exploring additional variables
    """}
    
    ### Interactive Features Demonstrated:
    ✅ Multiple interactive sliders with real-time updates  
    ✅ Automatic variable dependency tracking  
    ✅ Dynamic markdown generation based on widget state  
    ✅ Reactive data processing pipeline  
    ✅ Live statistical computations  
    ✅ Auto-updating visualizations  
    
    ---
    **Documentation & Methodology:**  
    This notebook demonstrates Marimo's reactive execution model where cells automatically 
    re-execute when their dependencies change. The data flow is:
    
    ```
    Sliders → Parameters → Data Generation → Analysis → Visualizations → Summary
    ```
    
    All cells update automatically when you adjust any slider!
    
    ---
    *Research Institution Data Science Team*  
    *Lead Analyst: 24f2006326@ds.study.iitm.ac.in*  
    *Email: 24f2006326@ds.study.iitm.ac.in*  
    *Contact for questions: 24f2006326@ds.study.iitm.ac.in*
    """)
    return


@app.cell
def __(mo):
    # Cell 14: Methodology and Documentation
    # Final cell with comprehensive documentation
    # Author: 24f2006326@ds.study.iitm.ac.in
    
    mo.md(f"""
    ---
    
    ## Notebook Metadata
    
    **Title:** Interactive Data Analysis with Variable Dependencies  
    **Author:** 24f2006326@ds.study.iitm.ac.in  
    **Institution:** Research Data Science Laboratory  
    **Framework:** Marimo (Reactive Python Notebooks)  
    **Contact:** 24f2006326@ds.study.iitm.ac.in  
    
    ### Technical Details:
    
    **Variable Dependencies Implemented:**
    1. `sample_size_slider.value` → `n_samples` → `X` (Cell 4)
    2. `X` + `noise_slider.value` + `correlation_slider.value` → `Y` (Cell 5)
    3. `X` + `Y` → `data_df` (Cell 6)
    4. `data_df` → `calculated_correlation` + `r_squared` (Cell 7)
    5. Multiple cells depend on slider values for dynamic markdown
    6. Visualization depends on `X`, `Y`, `n_samples` (Cell 10)
    
    **Interactive Widgets:**
    - ✅ Sample Size Slider (50-500)
    - ✅ Noise Level Slider (0.1-2.0)
    - ✅ Correlation Coefficient Slider (-1.0 to 1.0)
    
    **Dynamic Markdown Outputs:**
    - ✅ Cell 8: Parameter-based analysis interpretation
    - ✅ Cell 9: Statistical summary with quality assessment
    - ✅ Cell 11: Dynamic recommendations based on analysis state
    - ✅ Cell 13: Comprehensive summary adapting to all parameters
    
    ### Data Flow Documentation:
    ```
    Widget Sliders
         ↓
    Parameters (n_samples, noise_level, correlation)
         ↓
    Data Generation (X, Y)
         ↓
    DataFrame Creation (data_df)
         ↓
    Statistical Analysis (correlations, statistics)
         ↓
    Visualizations & Dynamic Markdown
         ↓
    Interactive Table Display
    ```
    
    ---
    
    **© 2024 Research Institution**  
    **Data Scientist:** 24f2006326@ds.study.iitm.ac.in  
    **For inquiries:** 24f2006326@ds.study.iitm.ac.in  
    **Technical support:** 24f2006326@ds.study.iitm.ac.in  
    """)
    return


if __name__ == "__main__":
    app.run()

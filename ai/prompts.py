def waste_analysis_prompt(
    fill_level,
    footfall,
    weather,
    weekend,
    prediction
):
    return f"""
You are an Environmental Sustainability Expert.

Analyze the following smart campus waste monitoring data.

Waste Bin Fill Level: {fill_level}%
Daily Footfall: {footfall}
Weather: {weather}
Weekend: {weekend}
ML Prediction: {prediction}

Provide the response in this format:

1. Situation Summary

2. Risk Level
(Low / Medium / High)

3. Reason

4. Recommended Actions
- Point 1
- Point 2
- Point 3

5. Sustainability Impact

Keep the response professional and concise.
"""




def water_analysis_prompt():
    return """
You are an Environmental Scientist and Water Quality Expert.

Analyze the uploaded water image carefully.

Return the response EXACTLY in the following format.

Water Type: ...

Water Color: ...

Visible Quality: ...

Possible Pollution: ...

Safety Status: Safe / Unsafe / Needs Testing

Water Quality Score: XX

AI Recommendation:
...

Sustainability Tips:
...

If the image quality is poor, mention that lab testing is required.

Keep the response professional.
"""
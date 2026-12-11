
# Starter educational guidance only. Extend with agronomist-reviewed local data.
ADVICE = {
 "uncertain": {
  "title": {"en":"Unable to identify reliably","hi":"विश्वसनीय पहचान नहीं हो सकी","mr":"विश्वासार्ह ओळख होऊ शकली नाही"},
  "steps": {
   "en":["Take a sharp photo in daylight, including the whole leaf.","Photograph several affected plants and both leaf surfaces.","Ask a local agricultural officer to confirm the cause before treatment."],
   "hi":["दिन के उजाले में पूरे पत्ते की स्पष्ट तस्वीर लें।","कई प्रभावित पौधों और पत्ते के दोनों तरफ की तस्वीर लें।","उपचार से पहले कृषि अधिकारी से कारण की पुष्टि करें।"],
   "mr":["दिवसा संपूर्ण पानाचा स्पष्ट फोटो घ्या.","अनेक बाधित झाडांचे आणि पानाच्या दोन्ही बाजूंचे फोटो घ्या.","उपचारापूर्वी कृषी अधिकाऱ्याकडून कारणाची खात्री करा."]
  },
  "medicine": {"en":"No pesticide or dose is recommended for an uncertain result.","hi":"अनिश्चित परिणाम के लिए किसी कीटनाशक या खुराक की सलाह नहीं दी जाती।","mr":"अनिश्चित निकालासाठी कीटकनाशक किंवा मात्रा सुचवली जात नाही."}
 }
}
def get_advice(label, crop):
    # No unverified chemical recommendations are generated.
    item = ADVICE["uncertain"].copy()
    item["detected_label"] = label
    item["crop"] = crop
    item["note"] = "A trained, validated model and locally reviewed crop-specific advice are required before diagnosis and treatment recommendations are enabled."
    return item

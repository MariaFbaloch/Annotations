import json

# Data to be converted
data = [
    {
    "File Name": "tiktok_dave_mik_6951524182735867142.mp4",
    "Annotation Description": "This video depicts one adult simulating the experience of a person smoking weed the first time. The person is seeking secondary reinforcement (peer) as a positive reinforcer. This positive reinforcement leads to the behavior that uses the drug. In using the drug, the person receives social rewards that reinforce the continuing behavior. Additionally, the state of the first time user is anxious which leads to increased arousal. As a result, the first time user experiences an unconditioned panic response in which the user believes their nose to be bleeding heavily.",
    "Behavior Identified": [
        "setting : drug-related",
        "reinforcement : positive",
        "reinforcer : secondary",
        "reward : social reward",
        "state :  anxious, arousal",
        "response : conditioned panic response"
    ],
    "Definition": "",
    "Reasoning": "",
    "Time Stamp": ""
    },
    {
    "File Name": "https://ksuemailprod.sharepoint.com/:v:/s/SPAR-KG/ET8K7errICNMm3WTVKsqTusBpQWevsAFnChfWBcY6YXVGg?e=5R7Zkb",
    "Annotation Description": "This video contains two adults comparing the different experiences of being under the influence of two drugs. The first observes low levels of arousal and seeks low levels of stimulation. In the first drug, the low levels of arousal cue a calmer environmental state and less impulsive behaviors. The second drug in the comparison increases arousal levels and encourages stimulation-seeking behaviors as evidenced by the behaviors of the person who appears second. This state contains a lack of impulse control and unpredictable behaviors.",
    "Behavior Identified": [
        "setting : drug-related",
        "state : less impulsive , low-level arousal",
        "state_type : environmental state",
        "non_associative_learning : low-level stimulation",
        "environmental_state : cue",
        "state_change :  high level of impulse , high level of arousal",
        "behavior_transition_type : stimulation seeking behavior"
    ],
    "Definition": "",
    "Reasoning": "",
    "Time Stamp": ""
    },
    {
        "File Name": "tiktok_kjirstenpatricia_7081739869973794090.mp4",
        "Annotation Description": "NA - This video contains drug language, but no behaviors related to its use.",
        "Behavior Identified": [
            "setting : drug-use"
        ],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "https://ksuemailprod.sharepoint.com/:v:/s/SPAR-KG/EVHrhC7KAdBIs1Algs0yoe4BNFzz4VyjmdeljEM_JNecEg?e=0X8G4A",
        "Annotation Description": "This video contains a person who is describing an experience smoking with a peer. In this scenario, the peer experiences increased levels of arousal while under the influence. As a result, their emotional state becomes disregulated and the resulting behavior is the admission of attraction to the person depicted in the video.",
        "Behavior Identified": [
            "setting : drug-related",
            "state: arousal, emotional",
            "outcome : admission to admmission"
        ],
        
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "https://ksuemailprod.sharepoint.com/:v:/s/SPAR-KG/EWnMa6VWkNlDtuUWVwN6apMB3rD5vYN4jYl4cuTax8HaTg?e=FGkWBu",
        "Annotation Description": "NA - This video contains minimal drug-related language. No abnormal or notable behavior patterns are observed. This video depicts a person who is putting on makeup. Occasionally, the person will cover their mouth to allegedly engage in drug behavior. However, the viewer cannot see what is behind the hands.",
        "Behavior Identified": {},
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "tiktok_slimesage_6975606488198810885.mp4",
        "Annotation Description": "This video shows a person describing their relationship with the present drug. The person describes how the drug became a habit by associating its use with calm feelings and positive social interactions. The drug was conditioned as a reinforcer through an operant process by consistently using the drug in positive peer interactions. Furthermore, the drug serves as a primary reinforcer for the person in the video via the admission that the person requires the drug to sleep and function throughout the day. This results in behavior cravings for the drug and increased sensitized states that the person now requires the drug use to reduce.",
        "Behavior Identified": {
            "setting": "drug use",
            "behavior pattern": "habit formation",
            "reinforcement": "positive",
            "reinforcer": "primary",
            "conditioning": "operant",
            "outcome": "admission to sleep, work",
            "state_change": "sensitized , cravings"
        },
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
     {
        "File Name": "tiktok_tahtianasherdenn_7026510501681155375.mp4",
        "Annotation Description": "NA - This video contains drug language, but no human behaviors related to its use. In this video, no human is observed using or being under the influence of drugs; however, there is an animal, who is not seen in the video, who had consumed the drugs and is sick.",
        "Behavior Identified": [
            "setting : drug use"
        ],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "tiktok_thewickedmunchies_6933749962182364422.mp4",
        "Annotation Description": "NA - This video contains drug-related language via emojis. This video also does not contain any drug-related behaviors since the subject of the video is a lighter that no longer is able to hold a flame.",
        "Behavior Identified": [
            "setting : drug-related"
        ],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "https://ksuemailprod.sharepoint.com/:v:/s/SPAR-KG/ER1kVEn0aB5Om77fVk7icVgBR_Kb6xqhi_tQnpc6EJHPMQ?e=zMV66N",
        "Annotation Description": "This video depicts one adult simulating their preferences as a regular drug user. This person states that they prefer high-intensity drug effects. Depending on the drug, this could mean the person has a goal of achieving either a high or low level of arousal. The presence of the drug increases incentive salience and cue the sensation-seeking behavior. As a result, they are rewarded by the desired outcome of high stimulation. ",
        "Behavior Identified": [
            "setting : drug use",
            "behavior type : sensation seeking behavior",
            "reinforcement : incentive salience",
            "reward : drug related",
            "outcome: high stimulation"
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "https://ksuemailprod.sharepoint.com/sites/SPAR-KG/_layouts/15/stream.aspx?id=%2Fsites%2FSPAR%2DKG%2FShared%20Documents%2FKDD%20development%2FData%20Collection%2FRaw%2FTikTok%2Ftiktok%5Fx1midnightlovex%5F7010121683033918725%2Emp4&referrer=StreamWebApp%2EWeb&referrerScenario=AddressBarCopied%2Eview%2E0999bd2c%2Db8f6%2D44d2%2D9e0d%2D7254e65dd791",
        "Annotation Description": "NA",
        "Behavior Identified": [
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
{
        "File Name": "7367104367469645102.mp4",
        "Annotation Description": "This post contains information explaining the preferences of an individual who has experience with a particular drug. The individual is describing their experience being high as experiencing high levels of arousal and stimulation seeking behaviors. The subjects also describes their experience coming off of their high. The individual describes the likelihood of anxious states as negative outcomes of the high. However, the individual claims to avoid associating the drug with penalty by practicing emotional regulation techniques.",
        "Behavior Identified": [
            "setting : drug use",
            "behavior type : stimulation seeking behavior",
            "state : high arousal, anxious",
            "outcomes : bad outcome",
            "punishment : negative punishment",
            "intervention : emotional regulation techniques"
            
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "7512725942725365023.mp4 ",
        "Annotation Description": "This post contains themes of overindulgence in a drug. The subject of this video is experiencing an abnormally high level of arousal and as a response, is being led to an anxious state. As a result of the high arousal, the subject is engaging in sensation-seeking behaviors in the form of vocal stimulations.",
        "Behavior Identified": [
            "setting : drug use",
            "behavior type : escalation behavior",
            "state : high arousal, anxious",
            "response : anxious",
            "outcome : bad outcome",
            "stimulation : vocal stimulations"
            
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

    {
        "File Name": "7501029987273723158.mp4",
        "Annotation Description": "This post contains a verbal description of hallucinations. The subject is in a state of high-arousal and is sensitive to sensory input. This is evidenced by existential behaviors and anxious states around mirrors. ",
        "Behavior Identified": [
            "setting : hallucinations",
            "behavior type : existential behavior",
            "state : high arousal, sensitized",
            "response : anxious"
            
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

    {
        "File Name": "7507713363598675231.mp4",
        "Annotation Description": "This post contains vocalizations of a person under the influence. The subject appears to be in a highly sensitized state in which the person is responding to their surroundings. Their response to their environment involves a highly emotional state in which the person appears to be angered by a few things in their surroundings. ",
        "Behavior Identified": [
            "setting : vocalizations",
            "state : highly sensitized",
            "response : highly emotional, anger"
            
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "7509496737464093954.mp4",
        "Annotation Description": "Error",
        "Behavior Identified": [
            
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
{
        "File Name": "7511651032158473494.mp4",
        "Annotation Description": "This post contains the conversation between an individual under the influence and a hallucinated figure. The subject under the influence appears to be in a distressed emotional state as evidenced in the conversation. The state slowly turns to anger as the conversation becomes slightly hostile. This behavior leads to an indifferent outcome because there is no additional behavior data to be gathered.",
        "Behavior Identified": [
            "settings : hallucinations",
            "state : distressed emotional state, anger",
            "outcome : bad outcome"
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "7508429456118172959.mp4",
        "Annotation Description": "NA",
        "Behavior Identified": [
            
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "7508946489507450155.mp4",
        "Annotation Description": "NA",
        "Behavior Identified": [
            
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
{
        "File Name": "7493487738944097558.mp4",
        "Annotation Description": "NA",
        "Behavior Identified": [
            
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "7512124874937077023.mp4",
        "Annotation Description": "NA",
        "Behavior Identified": [
            
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

{
        "File Name": "7503896097153174806.mp4",
        "Annotation Description": "This post contains a conversation between two adults about coping with a high. One individual appears to be in an anxious state about their hallucinations which is leading to impulsive behaviors that could be dangerous. As noted in the post, this would be a bad outcome. In response, their peers recommends regulatory behaviors and to stay still. They claim this will decrease arousal and decrease sensitivity to sensory input.",
        "Behavior Identified": [
            "setting : drug use",
            "behavior type : impulsive behavior",
            "outcome : bad outcome",
            "intervention : regulatory behaviors"
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
{
        "File Name": "Download(1).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "states : afraid , anxious , uncertain",
            "reward : social reward",
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

    {
        "File Name": "Download(2).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug promotion",
            "behavior : escalation behavior",
            "reinforcement : positive reinforcement",
            "reinforcer : primary"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

    {
        "File Name": "Download(3).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug demonstration",
            "behavior : escalation behavior",
            "reward : social reward"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

{
        "File Name": "Download(4).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "behavior : drug seeking behavior",
            "reward : social reward",
            "drug name : Tetrahydrocannabinol"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
{
        "File Name": "Download(5).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "state : stressed, unwind by smoking",
            "drug name : weed"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

{
        "File Name": "Download(6).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug promotion",
            "behavior : drug seeking behavior",
            "reward : drug reward",
            "reinforcment : positive reinforcement",
            "reinforcer : primary",
            "outcome : bad outcome",
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

    {
        "File Name": "Download(7).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "behavior : sensation seeking behavior",
            "behavior pattern : goal-directed behavior"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
     {
        "File Name": "Download(8).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "reward : social reward",
            "state : negative emotional state, irritation"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
     {
        "File Name": "Download(9).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "behavior : escalation behavior, behavior acquisition",
            "behavior pattern : habit formation behavior",
            "reward : social reward",
            "reinforcement : negative reinforcement, positive reinforcement",
            "reinforcer : primary reinforcer"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
{
        "File Name": "Download(10).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "behavior : habitual nehavior",
            "reinforcement : positive reinforcement"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "Download(11).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug comparision",
            "drug name: weed",
            "state : calmness, higher intensity vs low intensity"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "Download(12).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "drug : weed",
            "state : anxious"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "Download(13).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "behvaior :  habitual behavior",
            "reward : social reward"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "Download(14).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "behavior : drug seeking behavior",
            "state : frustration",
            "reinforcement : positive",
            "reinforcer : primary",
            "punishment : positive punishment"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "Download(15).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : unintended consequences",
            "drug name: weed",
            "reward : social reward, drug reward"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

    {
        "File Name": "Download(16).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : negative side effects",
            "drug use : weed",
            "outcome : penalty"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

    {
        "File Name": "Download(17).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : positive side effects",
            "drug use : weed",
            "conditioning : classical conditioning",
            "reinforcer : primary"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

    {
        "File Name": "Download(18).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug abstinence",
            "outcome : withdrawal",
            "reinforcement : negative reinforcement"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },

    {
        "File Name": "Download(19).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "drug name : weed",
            "addiction : weed",
            "state : positive emotion"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "Download(20).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "NA"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    },
    {
        "File Name": "Download(21).mp4",
        "Annotation Description": "",
        "Behavior Identified": [
            "setting : drug use",
            "state : frustration"
    
],
        "Definition": "",
        "Reasoning": "",
        "Time Stamp": ""
    }, 

]
# Save to a JSON file
with open("D:\\USA\Kansas State University\\Semester 1\\GRA\\SPARKG\\Annotations\\video_behavior_annotations.json", "w") as json_file:
    json.dump(data, json_file, indent=4)

print("JSON file created successfully!")

"""TAG Smart Integrated Solutions | Session 07: From Numbers to Insights."""
from __future__ import annotations
from pathlib import Path
import streamlit as st
st.set_page_config(page_title="TAG | Data Investigation Room",page_icon="🔍",layout="wide",initial_sidebar_state="expanded")
ROOT=Path(__file__).parent
NAV=["Mission","Investigation Loop","Analytical Lenses","Average Trap","Reporter vs Analyst","Investigation Challenge","Insight Summary"];TRACKED=NAV[:-1]
@st.cache_data(show_spinner=False)
def logo():
    try: return (ROOT / "logo.png").read_bytes()
    except FileNotFoundError: return None
def init():
    for x in TRACKED:st.session_state.setdefault(f"done_{x}",False)
    st.session_state.setdefault("investigation_score",None)
def progress():return round(sum(st.session_state[f"done_{x}"] for x in TRACKED)/len(TRACKED)*100)
def done(x,label="Mark this investigation step complete"):
    if st.button(label,key=f"done{x}",use_container_width=True):st.session_state[f"done_{x}"]=True;st.toast("Progress recorded.")
def hero(k,h,p):st.markdown(f'<div class="hero"><div class="eyebrow">{k}</div><h1>{h}</h1><p>{p}</p></div>',unsafe_allow_html=True)
def card(t,b,i=""):st.markdown(f'<div class="card"><div class="card-title">{i} {t}</div>{b}</div>',unsafe_allow_html=True)
def css():st.markdown("""<style>
.stApp{background:radial-gradient(circle at 90% -5%,#124e78 0,transparent 31%),#071220}[data-testid="stSidebar"]{background:#091d32;border-right:1px solid #275377}.hero{padding:2.35rem 2.5rem;margin:.25rem 0 1.4rem;border:1px solid #2b668e;border-radius:20px;background:linear-gradient(125deg,#103b62,#0b1829 70%)}.hero h1{font-size:clamp(2.1rem,4vw,3.7rem);line-height:1.05;margin:.3rem 0 .65rem;color:#fff}.hero p{margin:0;max-width:790px;color:#c9e0f2;font-size:1.07rem}.eyebrow{color:#68dcff;font-weight:700;letter-spacing:.15em;font-size:.75rem;text-transform:uppercase}.card{height:100%;min-height:112px;padding:1.05rem 1.1rem;border:1px solid #285679;border-radius:13px;background:linear-gradient(145deg,#102b47,#0a192b);color:#cbddea}.card-title{font-size:1.05rem;font-weight:700;color:#fff;margin-bottom:.4rem}.loop{display:grid;grid-template-columns:repeat(6,1fr);gap:7px}.loop div{text-align:center;padding:.75rem .25rem;border:1px solid #33719a;border-radius:8px;background:#104164;color:#edf9ff}.insight{padding:1rem;border-left:4px solid #56dcff;background:#102c43;border-radius:8px}.trap{padding:1rem 1.15rem;border-left:4px solid #f2bb54;background:#2a2318;border-radius:8px}.score{padding:1rem;border:1px solid #3989b2;background:#0d3650;border-radius:12px;text-align:center;color:#e6f9ff}.score b{font-size:2rem;color:#79e5ff}@media(max-width:700px){.hero{padding:1.5rem}.loop{grid-template-columns:1fr 1fr}}
</style>""",unsafe_allow_html=True)
def sidebar():
    with st.sidebar:
        if x:=logo():st.image(x,width=155)
        else:st.markdown("### TAG\nSmart Integrated Solutions")
        st.markdown("### Data Investigation Room");st.caption("Power BI for Business Data Analysis");st.divider();st.markdown("**SESSION 07 / 12**");st.caption("PHASE 03 — INSIGHT");st.progress(progress()/100);st.caption(f"{progress()}% investigation progress");p=st.radio("Session navigation",NAV,label_visibility="collapsed");st.divider();st.caption("Core principle");st.markdown("**The initial metric is a trigger—not the deliverable.**")
    return p
def mission():
    hero("Session 07 · NovaMart · Data Investigation Room","Don’t report the number. Investigate it.","Metrics and context tell you what happened. This session turns that signal into an evidence-backed explanation and a decision.")
    card("NOVA MART SIGNAL","Revenue is down <b>12%.</b>","🔍")
    pick=st.radio("What do you do next?",["Send the number to management","Ask why it changed and investigate dimensions","Build more KPI cards","Assume all regions declined"],index=None)
    if st.button("Reveal investigator response",type="primary"):
        if pick and pick.startswith("Ask why"):st.success("Correct. ‘Revenue decreased’ is a factual observation, not an analytical insight. Formulate questions to isolate drivers.")
        else:st.warning("Finding a number is not analysis. The initial metric starts the investigation journey—it never finishes it.")
    done("Mission","Open the investigation")
def loop():
    hero("Investigation Loop","Move systematically from signal to decision.","Professional analysts observe a variance, form targeted questions, investigate dimensions and drivers, then explain evidence for action.")
    stages=["QUESTION","OBSERVE","BREAK DOWN","COMPARE","INVESTIGATE","EXPLAIN"]
    st.markdown('<div class="loop">'+''.join(f'<div><b>{x}</b></div>' for x in stages)+'</div>',unsafe_allow_html=True)
    tabs=st.tabs(stages)
    detail=[("Question","What business question does the signal create? Example: Why did revenue decline this month?"),("Observe","State the factual metric variance: revenue decreased 12% MTD."),("Break Down","Deconstruct the aggregate by region, product, customer, channel, or time."),("Compare","Use a relevant baseline, target, region, product, store, or cohort to reveal variance."),("Investigate","Test contributors, segments, outliers, and relationships; form hypotheses without confusing correlation with cause."),("Explain","Synthesize evidence into an insight, implication, and recommendation.")]
    for tab,(title,text) in zip(tabs,detail):
        with tab:card(title,text,"→")
    st.markdown("<div class='insight'><b>Observation → Investigation → Insight</b><br>Observation: Revenue decreased 12% MTD. Investigation: North contributes 82% of decline; Product X discounting rose. Insight: aggressive regional discounting reduced average order yield while volume stayed flat.</div>",unsafe_allow_html=True)
    done("Investigation Loop")
def lenses():
    hero("Nine Analytical Lenses","Ask a better next question.","Different lenses reveal different drivers. Select a lens, see its question and visual approach, then try its mini challenge.")
    data={
    "Trend":("What changed over time?","Revenue trajectory by month; look for pace, volatility, and inflection points.","A sudden June decline after stable growth is an inflection point."),
    "Comparison":("Which is higher or lower?","Compare revenue by region, product, store, or cohort.","Compare North versus other regions before treating a total decline as widespread."),
    "Contribution":("Who is driving the result?","Waterfall / decomposition: Branch A +$50K, Branch B −$150K = total −$100K.","Branch B is the true driver, even though the aggregate only shows −$100K."),
    "Ranking":("Who are the top and bottom performers?","Rank stores, products, or accounts to focus attention on extremes.","Ranking identifies a bottom performer but does not explain its root cause."),
    "Segmentation":("Which groups behave differently?","Segment customer tier, product family, or acquisition channel.","Enterprise, SMB, and Consumer can have distinct purchasing cycles."),
    "Variance":("Actual versus expected?","Compare actual performance with target, budget, forecast, or benchmark.","A Q3 miss of 12% needs a benchmark—not just an absolute total."),
    "Outliers":("What is unusual?","Inspect observations far from the distribution: error, special event, or genuine business shift.","A flash sale can be a special event, not a repeatable trend."),
    "Relationships":("Do variables move together?","Explore discount rate vs sales volume or marketing spend vs acquisition.","A relationship helps form a hypothesis; it does not prove causation."),
    "Root Cause":("What could explain the pattern?","Connect evidence to business operations: supply, pricing, competition, customer mix, seasonality.","Supply shortage may explain a volume drop — but test the hypothesis before claiming causation."),}
    tabs=st.tabs(list(data))
    for tab,(name,(question,visual,challenge)) in zip(tabs,data.items()):
        with tab:
            card(name,f"<b>Question:</b> {question}<br><br><b>Approach:</b> {visual}","◈")
            if name=="Root Cause":
                st.markdown("**Root-cause standard:** Signal → possible causes → evidence → testing → supported explanation → limitations.")
                st.markdown("Do not confuse correlation with proof. A root-cause conclusion must survive the question: *What else could explain this?*")
            st.info(f"Mini challenge: {challenge}")
            answer=st.radio("Is this a useful next lens?",["Yes","No"],index=None,key=f"lens{name}")
            if answer:st.caption("Good. The next question should reduce uncertainty, not merely repeat the observation." if answer=="Yes" else "Reconsider: each lens can be useful when matched to the question.")
    done("Analytical Lenses")
def average():
    hero("Average Trap","The average can hide the story.","Average customer revenue is $500—but central tendency alone can conceal skew, spread, and distinctive customer behaviour.")
    card("Reported metric","Average customer revenue = <b>$500</b>","∑")
    reveal=st.button("Reveal the customer distribution")
    if reveal or st.session_state.get("avg_revealed",False):
        st.session_state.avg_revealed=True
        st.markdown('<div class="loop"><div>900 customers<br><b>$100–$250</b></div><div>80 customers<br><b>$300–$800</b></div><div>19 customers<br><b>$1K–$5K</b></div><div>1 VIP customer<br><b>$250K</b></div><div>Mean<br><b>$500</b></div><div>Median<br><b>~$180</b></div></div>',unsafe_allow_html=True)
        q=st.radio("Does the average tell the whole story?",["Yes—the mean is the typical customer","No—outliers can distort the mean; inspect median and distribution"],index=None)
        if q:
            if q.startswith("No"):st.success("Correct. A single VIP can distort the mean. Median resists extreme values and may better represent the typical customer experience.")
            else:st.warning("Inspect distribution, spread, variance, and percentiles. The mean is highly sensitive to extreme outliers.")
    done("Average Trap")
def reporter():
    hero("Reporter vs Analyst","The analyst asks the question the reporter stops before.","A reporter supplies a fact. An analyst follows the evidence until it becomes actionable.")
    a,b=st.columns(2)
    with a:card("Reporter","“North sales declined 18%.”<br><br>States the observation and leaves interpretation to stakeholders.","▣")
    with b:card("Analyst","“Why? Was it Product X, a customer segment, discounting, price, or volume? What evidence points to an actionable cause?”","🔍")
    choices=["Break down North by Product X and compare discount rate, volume, and margin","Repeat ‘North declined 18%’ on another visual","Conclude discounting caused the decline without evidence"]
    pick=st.radio("Choose the analyst’s next move",choices,index=None)
    if st.button("Inspect analyst move"):
        if pick==choices[0]:st.success("Strong. This follows contribution, segmentation, comparison, and relationship lenses to test a plausible driver.")
        else:st.warning("Do not repeat the observation or turn a correlation into a conclusion. Break down the result and test evidence.")
    done("Reporter vs Analyst")
def challenge():
    hero("NovaMart Investigation Challenge","Choose the next analysis that reduces uncertainty.","Result: Revenue is down 10%; order count is flat; Average Order Value is down 10%; North has the steepest decline; Product X has the largest margin erosion.")
    stages=[
    ("What should you investigate first?",["Break down North / Product X and compare discount rate, volume, and margin","Celebrate flat order count","Stop after reporting revenue decline"],0),
    ("Volume is flat while AOV and margin fall. What is a testable hypothesis?",["Aggressive discounting may be reducing order yield","Revenue decline has no driver","North is always weak"],0),
    ("What evidence best tests that hypothesis?",["Discount rate and average selling price by Product X, North, and time","A prettier dashboard theme","Only the overall revenue total"],0),
    ("Which is the responsible analyst conclusion?",["Evidence supports a working explanation; validate promotional rules before recommending action","Discounting definitely caused the decline","Nothing can be learned"],0)]
    points=0
    for i,(q,opts,correct) in enumerate(stages,1):
        pick=st.radio(q,opts,index=None,key=f"inv{i}");points+=pick==opts[correct]
    if st.button("Score investigation",type="primary",use_container_width=True):
        score=points*25;st.session_state.investigation_score=score
        if score==100:st.session_state["done_Investigation Challenge"]=True
        st.markdown(f"<div class='score'><b>{score}/100</b><br>Evidence-led investigation choices</div>",unsafe_allow_html=True)
        if score==100:st.success("You progressed from a symptom to a defensible working explanation without confusing a relationship with proof.")
def summary():
    hero("Insight Summary","Numbers start the conversation.","The final deliverable is not a chart or a raw metric: it is an evidence-backed explanation that guides a decision.")
    a,b,c=st.columns(3)
    with a:card("Investigation progress",f"{progress()}%","🔍")
    with b:card("Challenge score",f"{st.session_state.investigation_score}/100" if st.session_state.investigation_score is not None else "Not attempted","🔍")
    with c:card("Next skill","Data Visualization & Dashboard UX","→")
    st.markdown("## The first number is rarely the final answer.")
    st.markdown("#### Professional Artifact")
    card("Insight Card", "Your structured investigation output: observation, evidence, insight, business implication, recommendation or next action, and any limitation or uncertainty that the decision-maker should know.", "🔍")
    if st.session_state.investigation_score==100:st.success("NEXT UNLOCKED: SESSION 08 — DATA VISUALIZATION & DASHBOARD UX")
    else:st.info("Complete the investigation challenge to unlock Session 08.")
    text=f"TAG Smart Integrated Solutions — Session 07: From Numbers to Insights\nChallenge score: {st.session_state.investigation_score if st.session_state.investigation_score is not None else 'Not attempted'}\nKey takeaway: The first number is rarely the final answer.\nNext: Session 08 — Data Visualization & Dashboard UX\n"
    st.download_button("Download investigation summary",text,"TAG_Session_07_Investigation_Summary.txt","text/plain",use_container_width=True)
def main():
    init();css();p=sidebar();{"Mission":mission,"Investigation Loop":loop,"Analytical Lenses":lenses,"Average Trap":average,"Reporter vs Analyst":reporter,"Investigation Challenge":challenge,"Insight Summary":summary}[p]()
if __name__=="__main__":main()

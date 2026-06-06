import streamlit as st

st.set_page_config(page_title="AI语音工坊 · 成本明细", page_icon="💰", layout="centered")

st.markdown("""
<style>
.stApp { background: linear-gradient(175deg, #0f1722, #1a2740, #162030) !important; }
h1 { color: #e0c080 !important; text-align: center; }
.cost-table { width: 100%; border-collapse: collapse; margin: 10px 0; }
.cost-table th { background: rgba(224,192,128,.12); color: #d4a853; padding: 12px; text-align: left; border-bottom: 1px solid rgba(255,255,255,.08); font-size: 14px; }
.cost-table td { padding: 12px; border-bottom: 1px solid rgba(255,255,255,.04); color: #c8cdd4; font-size: 14px; }
.cost-total { font-size: 20px; font-weight: 800; color: #d4a853; text-align: right; padding: 16px; }
.cost-discount { color: #e74c3c; font-weight: 700; font-size: 15px; }
.cost-final { font-size: 28px; font-weight: 900; color: #2ecc71; text-align: right; padding: 16px; }
.cost-note { color: #8899aa; font-size: 12px; text-align: center; margin-top: 20px; }
.subtitle { color: #7f8fa0; text-align: center; font-size: 14px; margin-bottom: 30px; }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>💰 AI语音工坊 · 成本明细</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>庭锋装饰集团 & 那隆家私</p>", unsafe_allow_html=True)

st.markdown("### 一、那隆家私 · 语音工坊")
st.markdown("""
<table class="cost-table">
<tr><th>成本项</th><th>明细</th><th style="text-align:right">金额</th></tr>
<tr><td>阿里云声音复刻训练</td><td>专属音色模型训练</td><td style="text-align:right">¥300</td></tr>
<tr><td>音色调试 & 验证</td><td>测试合成、微调参数、确保自然度</td><td style="text-align:right">¥200</td></tr>
<tr><td>家具行业模板定制</td><td>产品介绍/促销/客户回访等场景</td><td style="text-align:right">¥500</td></tr>
<tr><td colspan="2" style="text-align:right;color:#d4a853;font-weight:700">小计</td><td style="text-align:right;color:#d4a853;font-weight:700">¥1,000</td></tr>
</table>
""", unsafe_allow_html=True)

st.markdown("### 二、庭锋装饰集团 · 语音工坊")
st.markdown("""
<table class="cost-table">
<tr><th>成本项</th><th>明细</th><th style="text-align:right">金额</th></tr>
<tr><td>阿里云声音复刻训练</td><td>5位员工 × 每人10分钟样本 + AI模型训练</td><td style="text-align:right">¥1,000</td></tr>
<tr><td>音色调试 & 验证</td><td>每人测试合成、微调参数、确保自然度</td><td style="text-align:right">¥300</td></tr>
<tr><td>装修行业模板定制</td><td>咨询/开工/进度/回访/品牌宣传等7个场景</td><td style="text-align:right">¥500</td></tr>
<tr><td colspan="2" style="text-align:right;color:#d4a853;font-weight:700">小计</td><td style="text-align:right;color:#d4a853;font-weight:700">¥1,800</td></tr>
</table>
""", unsafe_allow_html=True)

st.markdown("### 三、平台服务费用")
st.markdown("""
<table class="cost-table">
<tr><th>成本项</th><th>明细</th><th style="text-align:right">金额</th></tr>
<tr><td>云端服务器部署</td><td>Streamlit Cloud + 域名 + HTTPS × 2套</td><td style="text-align:right">¥200</td></tr>
<tr><td>一年技术维护</td><td>声音模型更新、模板增改、bug修复</td><td style="text-align:right">¥300</td></tr>
<tr><td>API调用预充值</td><td>阿里云百炼语音合成</td><td style="text-align:right">¥200</td></tr>
<tr><td colspan="2" style="text-align:right;color:#d4a853;font-weight:700">小计</td><td style="text-align:right;color:#d4a853;font-weight:700">¥700</td></tr>
</table>
""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("""
<table class="cost-table">
<tr><td colspan="2" class="cost-total">成本合计</td><td class="cost-total">¥3,500</td></tr>
<tr><td colspan="2" style="text-align:right;color:#e74c3c;font-weight:700">润锋合作方老客户减免（免除开发利润）</td><td class="cost-discount" style="text-align:right">-¥901</td></tr>
<tr><td colspan="2" class="cost-final">实收</td><td class="cost-final">¥2,599</td></tr>
</table>
""", unsafe_allow_html=True)

st.markdown("<p class='cost-note'>以上为润锋代为对接阿里云官方的服务成本。开发利润已代为免除。<br>润锋 · 让每个声音都被听见</p>", unsafe_allow_html=True)

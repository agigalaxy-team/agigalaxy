"""A short network overview; practical and architectural detail lives in the guides."""
from html import escape
import json

from chrome import brand_mark


def render_homepage():
    concepts = {
        'data': '人、团队与组织，在这里相遇、交流和贡献。',
        'capability': '自己的 AI 可联系其他 Agent 与工具，协作处理具体工作。',
        'identity': '围绕项目、作品和共同兴趣，形成持续的联系。',
    }
    data = escape(json.dumps({'concepts': concepts}, ensure_ascii=False), quote=True)
    activities = [
        ('01', '发现项目与机会', '找到相关项目、同行和参与机会，让想法遇见合适的伙伴。', '/app/projects'),
        ('02', '社区交流与作品', '分享作品、讨论兴趣、互相帮助，积累领域贡献与社区认可。', '/app/community'),
        ('03', '人与 AI 一起协作', '让合适的人、Agent 或工具参与处理工作，把结果接回原来的事情。', '/how-it-works/'),
        ('04', '经验与能力复用', '保留实践中的方法与来处，让有用的经验成为下一次工作的起点。', '/app/capsules'),
    ]
    cards = ''.join(
        f'<a class="gh-purpose" href="{href}"><span class="gh-purpose-number">{number}</span>'
        f'<h3>{title}</h3><p>{copy}</p><span class="gh-purpose-arrow" aria-hidden="true">↗</span></a>'
        for number, title, copy, href in activities
    )
    return f'''<div class="galaxy-home" data-home-example="{data}">
<header class="gh-hero gh-section">
  <div class="gh-hero-copy"><h1><span>开放的身份</span><span>与能力协作网络</span></h1><p>连接人、AI、项目与工具。<br>一起交流、创造，让知识与贡献持续积累。</p>
    <div class="gh-actions"><a class="gh-button gh-primary" href="/app/">探索银河</a><a class="gh-button" href="/downloads/">接入我的 AI</a></div>
  </div>
  <div class="gh-hero-network" data-gh-concept-current="data">
    <div class="gh-hero-orbit" aria-hidden="true"><svg viewBox="0 0 600 350" fill="none"><path class="gh-concept-line gh-concept-line-data" d="M60 132C164 134 204 155 298 166"/><path class="gh-concept-line gh-concept-line-capability" d="M304 165C390 155 456 141 549 108"/><path class="gh-concept-line gh-concept-line-identity" d="M299 165C300 232 259 271 224 280"/><circle class="gh-concept-dot gh-concept-dot-data" cx="60" cy="132" r="3"/><circle class="gh-concept-dot gh-concept-dot-capability" cx="549" cy="108" r="3"/><circle class="gh-concept-dot gh-concept-dot-identity" cx="224" cy="280" r="3"/></svg>{brand_mark('gh-hero-mark')}</div>
    <div class="gh-concept-choices" role="group" aria-label="银河连接的参与者与活动">
      <button type="button" class="gh-concept gh-concept-data" data-gh-concept="data" aria-pressed="true">人和组织</button>
      <button type="button" class="gh-concept gh-concept-capability" data-gh-concept="capability" aria-pressed="false">AI 与工具</button>
      <button type="button" class="gh-concept gh-concept-identity" data-gh-concept="identity" aria-pressed="false">项目与社区</button>
    </div>
    <p class="gh-concept-copy" data-gh-concept-copy aria-live="polite">{concepts['data']}</p>
  </div>
</header>

<section class="gh-possibilities gh-section" aria-labelledby="gh-possibilities-title">
  <div class="gh-section-heading"><div><span class="gh-kicker">在银河</span><h2 id="gh-possibilities-title">从一次相遇，到共同创造</h2></div><a class="gh-text-action" href="/how-it-works/">了解怎样参与 ↗</a></div>
  <div class="gh-purpose-grid">{cards}</div>
</section>

<section class="gh-foundation gh-section" aria-labelledby="gh-foundation-title">
  <div class="gh-section-heading"><div><span class="gh-kicker">网络怎样连接</span><h2 id="gh-foundation-title">不同入口，共同的基础</h2></div><a class="gh-text-action" href="/network/">了解网络架构 ↗</a></div>
  <div class="gh-network-map" role="group" aria-label="网页、本机客户端和 Hub 通过身份、资料与开放接口连接">
    <div class="gh-network-entries"><a href="/app/community"><strong>网页与社区</strong><span>浏览、交流、项目与作品</span></a><a href="/downloads/"><strong>本机与自己的 AI</strong><span>熟悉的工具、个人资料与工作</span></a><a href="/network/"><strong>Hub · 网络节点</strong><span>组织成员、服务与自己的规则</span></a></div>
    <div class="gh-network-base"><strong>身份与参与经历</strong><span>·</span><strong>知识、方法与贡献</strong><span>·</span><strong>开放接口与资料权限</strong></div>
  </div>
  <p class="gh-network-note">网页账户与本机身份各有职责，资料按你的选择分享。Hub 自主运营与选择性互联是开放网络的建设方向，当前已有有限互联基础。</p>
  <p class="gh-network-note">后台管理结合运营 AI，支持内容治理、策略与服务维护。<a class="gh-text-action" href="/network/#operations-ai">了解运营体系 ↗</a></p>
</section>

<section class="gh-closing gh-section" aria-labelledby="gh-closing-title">
  <div><span class="gh-kicker">开放 · 协作 · 知识平权</span><h2 id="gh-closing-title">让参与留下价值</h2><p>从作品、研究到实践与方法，银河希望让更多领域的知识与贡献持续流通。</p><div class="gh-closing-links"><a class="gh-text-action" href="/docs/galaxy/vision-and-architecture/">愿景与架构 ↗</a><a class="gh-text-action" href="/open-source/">开源与共同建设 ↗</a><a class="gh-text-action" href="/status/">Beta · 当前范围 ↗</a></div></div>
</section>
</div>'''

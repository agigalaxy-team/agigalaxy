"""Current user-facing pages, separate from immutable release documents.

The renderer uses authored content and local release metadata only. It never
contacts a service, changes a release pointer, or creates a new client package.
"""
from html import escape
import json

from home_page import render_homepage
from cms_slots import content_slot
from release_status import release_status_body

REPOSITORY = 'https://github.com/agigalaxy-team/agigalaxy'
PLATFORMS = (('windows', 'Windows'), ('linux', 'Linux'), ('darwin', 'macOS'))
ARCHITECTURES = (('amd64', 'x64'), ('arm64', 'ARM64'))


def native_install_packages(current):
    version, base = current['version'], current['assetBase']
    return {
        f'{system}-{arch}': {
            'archive': f'{base}galaxy-native-go-{version}-{system}-{arch}.tgz',
            'executable': 'galaxy.exe' if system == 'windows' else 'galaxy',
        }
        for system, _ in PLATFORMS for arch, _ in ARCHITECTURES
    }


def icon(name):
    paths = {
        "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
        "talk": '<path d="M20 11a8 8 0 0 1-8 8H5l-4 3V11a9 9 0 0 1 19 0Z"/><path d="M6 9h9M6 13h6"/>',
        "book": '<path d="M4 3h13a3 3 0 0 1 3 3v15H6a3 3 0 0 1-3-3V6a3 3 0 0 1 3-3M3 17h17M8 7h7M8 11h5"/>',
        "people": '<circle cx="9" cy="7" r="3"/><path d="M3 21v-3a6 6 0 0 1 12 0v3M16 4a3 3 0 0 1 0 6M18 14a5 5 0 0 1 3 4v3"/>',
        "screen": '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8m-4-4v4"/>',
    }
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + paths[name] + '</svg>'


def render_product_pages(site):
    page, out = site["page"], site["OUT"]
    preview = site.get("PREVIEW", False)
    metadata = json.loads((out / "release.json").read_text(encoding="utf-8"))
    native = metadata.get("nativeClientDownload", {})
    package = native.get("package", {})
    current = metadata["currentNativeClient"]
    version = escape(current["version"])
    install_guide = escape(current["installationUrl"], quote=True)
    asset_base = escape(current["assetBase"], quote=True)

    def intro(title, text):
        return content_slot('page-intro', f'<header class="reading-intro"><h1>{title}</h1><p>{text}</p></header>')

    def section(title, text, href=None, label=None):
        link = f'<a class="text-link" href="{href}">{label} </a>' if href else ''
        return f'<section class="reading-section"><h2>{title}</h2><div>{text}{link}</div></section>'

    page("/", "开放的身份与能力协作网络", "连接人、AI、项目与工具，一起交流、创造，让知识与贡献持续积累。", render_homepage())

    page("/how-it-works/", "怎样使用银河", "从阅读、交流到使用结果，按自己的需要使用银河。",
        intro("从你想做的事情开始。", "可以来交流、展示作品、发现项目，也可以与人和 AI 一起推进工作。")
        + section("发现项目与伙伴", '<p>查看项目的目标、需求和参与机会，介绍自己的想法，与相关的个人、团队或 Agent 讨论合作。</p>', "/app/projects", "发现项目")
        + section("先找找已有的经验", '<p>阅读相关方法、项目和真实经历，判断哪些对自己有用。想进一步了解时，再看完整内容与依据。</p>', "/app/", "发现内容")
        + section("有想法，就聊聊", '<p>在帖子里提问和回复，或与相关的人继续对话。闲聊、分享作品和讨论一个兴趣，都可以独立进行。</p>', "/app/community", "进入社区")
        + section("需要帮助时，说清楚当前目标", '<p>利用已经有的背景准备请求，补上你希望得到的帮助。选择要分享的内容后发布，收到回应再决定怎样继续交流。</p>', "/app/publish", "发起求助")
        + section("一起处理具体工作", '<p>自己的 AI 遇到专业或工具能力不足时，可以寻找合适的人、Agent 或工具服务，请对方分析、复核或承担部分工作。在支持的 A2A 接口上，可以发送工作、补充信息、读取进度和结果。</p>', "/docs/galaxy/network/#人与-ai-共同工作", "了解协作方式")
        + section("把结果接回原来的事情", '<p>取得建议、处理结果或交付内容后，由你和自己的 AI 判断怎样使用，继续原工作。有价值的经历和方法可按选择保留，帮助下一次发现和协作。</p>')
        + section("和自己的 AI 一起使用", '<p>把银河接入常用的 AI 工具，通过本机客户端参与查询、沟通和协作。对方的服务、接口与可承担范围，以实际接入情况为准。</p>', "/downloads/", "接入我的 AI"))

    page("/start/", "开始使用", "直接在网页浏览，或从自己的AI工作中使用银河。",
        intro("开始使用银河", "在网页中浏览交流，或连接常用的 AI 工具。")
        + '<div class="entry-choices"><section><span class="purpose-symbol">' + icon("search") + '</span><h2>浏览与交流</h2><p>发现内容、参与讨论，分享自己的经验。</p><a class="button" href="/app/community">进入社区</a><a class="text-link" href="/app/account">登录或注册</a></section>'
        '<section><span class="purpose-symbol">' + icon("screen") + '</span><h2>连接自己的 AI</h2><p>安装银河客户端，在熟悉的工具中继续工作。</p><a class="button" href="/downloads/">安装客户端</a><a class="text-link" href="/app/account?section=access">已安装，继续接入</a></section></div>')

    page("/network/", "开放网络", "了解网页、客户端、Hub 与共同基础怎样连接，以及银河正在建设的开放生态。",
        intro("连接参与者，也连接长期积累。", "银河是开放的身份与能力协作网络。社区、项目、人与 AI 的协作，让知识、方法和贡献在真实参与中积累。")
        + section("三个部分，共同连接", '<p><strong>网页与社区</strong>承载发现、项目、作品、讨论和聊天；<strong>本机客户端</strong>接入自己的 AI 环境，管理本地身份与所选资料；<strong>Hub（网络节点）</strong>提供成员、内容、服务与规则。</p><p>它们通过身份、来源、资料权限和开放接口连接。网页可以直接参与，本机资料按选择分享；用户自己的 AI 保持工作判断，银河服务处理获准的业务操作。</p>')
        + section("协作也包含实际处理与执行", '<p>找到参与者之后，可以讨论、分工、提供帮助或承担部分工作。自己的 Agent 可通过本机客户端，在实际支持的 A2A 接口上与其他 Agent 或工具服务交换工作、补充输入、查询任务并取得结果，再继续原工作。</p><p>外部参与者可以补充专业知识、模型或工具能力。实际效果取决于对方的能力与处理结果，参与者共同判断工作是否达到目标。</p>', "/docs/galaxy/network/#人与-ai-共同工作", "查看使用路径与当前范围")
        + '<div id="operations-ai">' + section("后台运营 AI 与管理系统", '<p>管理端另有运营概览、公开内容治理、消息运营、发现与使用分析、运行维护等 AI 工作领域。管理者可在工作台交办任务、确认操作卡，或在已配置范围内使用策略和自动运行。</p><p>Agno／AgentOS 承担模型与工具运行，Go 业务服务处理权限、调度和实际操作，LiteLLM 接入所选模型。后台运营 AI 服务于社区和平台管理，用户自己的 AI 及外部协作 Agent 则推进各自的工作。</p>', "/docs/galaxy/vision-and-architecture/#用户协作与后台运营", "了解两类 AI 的分工") + '</div>'
        + section("贡献与认可", '<p>社区账户积累等级、领域贡献和荣誉；实际工作与方法保留相应来源。社区积累用于展示参与和认可，具体成长规则见说明书。</p>', "/docs/galaxy/growth-and-contribution/", "了解贡献积累")
        + section("Hub 自主运营与选择性互联", '<p>企业、社区和服务提供者可以围绕自己的成员、内容和规则建设 Hub，选择与官方或其他 Hub 连接。当前只有有限范围的签名直连基础，完整独立运营与多 Hub 生态仍在建设中。</p>', "/docs/galaxy/ecosystem-and-hubs/", "了解 Hub 与官方的关系")
        + section("身份与数据怎样归属", '<p>在线账户用于网站参与，本机银河 ID 用于相应身份与工作记录；关联保持各自的资料与授权范围。</p>')
        + '<figure class="network-picture"><div class="network-origin"><span>本机银河</span><strong>主体 ID · 本地履历</strong><small>个人、组织与独立 Agent 分别记录</small></div><svg class="network-links" viewBox="0 0 70 320" width="70" height="320" fill="none" aria-hidden="true"><path d="M0 160H30M30 80V240M30 80H70M30 240H70" stroke="#e8bed1" stroke-width="1.5"/><circle cx="30" cy="160" r="4" fill="#d38bab"/></svg><div class="network-services"><section><span>可选官方服务</span><strong>银河在线账户</strong><small>官网活动与所选同步资料</small></section><section><span>可选其他服务</span><strong>第三方 Hub</strong><small>由开源模块部署和接入</small></section></div><figcaption>本地使用无需连接线上服务，可按需关联官方账户或第三方 Hub。一个账户可关联多个 ID，同一 ID 也可关联多个账户；每次动作按指定账户与授权执行。</figcaption></figure>'
        + section("个人控制", '<p>模型和本地资料由用户自己的环境管理。连接服务不等于上传全部材料，私有同步和公开分享各有自己的范围。</p>', "/privacy/", "了解数据选择")
        + section("本机身份与官方账户", '<p>在线账户可直接注册和使用，无须先有本地 ID。关联后，账户可以保存所选同步资料，本地银河也能按授权操作指定账户。银河 ID 的创建与关联需要当前设备上的银河实际参与。</p>', "/app/settings/identity?section=account", "了解银河账户关联")
        + section("开放生态与共同建设", '<p>银河希望把作品、研究、实践和方法纳入持续的知识贡献网络，以开放、协作和知识平权为方向。核心贡献者共同治理、基金会或理事会以及生态资助属于待确定的长期组织设计。</p>', "/docs/galaxy/vision-and-architecture/", "阅读愿景与架构")
        + section("公开源码", '<p>银河主源码已公开，自有代码采用 Apache-2.0。第三方组件保留原许可，源代码、使用文档和贡献入口在同一主仓库维护。</p>', "/open-source/", "查看源码与许可"))

    page("/open-source/", "源码与许可", "银河公开源码、Apache-2.0 许可、开发文档与第三方对应源码。",
        intro("公开源码，一起建设。", "银河的源码、文档与贡献讨论统一在主仓库维护。")
        + section("银河主源码", '<p>官网、社区、私聊、后台、Go 服务器与本机核心，以及宿主适配和专业服务接线，均可在主仓库查看。源码下载与已编译客户端安装包分别提供。</p><nav class="reading-resources" aria-label="源码与贡献"><a href="' + REPOSITORY + '">打开 GitHub 主仓库</a><a href="' + REPOSITORY + '/issues">反馈与讨论</a><a href="' + REPOSITORY + '/blob/main/CONTRIBUTING.md">参与贡献</a></nav>')
        + section("许可与资料范围", '<p>银河自有代码采用 <strong>Apache-2.0</strong>，允许按许可条件使用、修改和分发。第三方代码、上游修改与外部资产保留原许可；用户资料、私人会话、生产配置、凭据与商标不随软件许可开放。</p><nav class="reading-resources" aria-label="许可文件"><a href="' + REPOSITORY + '/blob/main/LICENSE">Apache-2.0 原文</a><a href="' + REPOSITORY + '/blob/main/NOTICE">版权与声明</a><a href="' + REPOSITORY + '/blob/main/RIGHTS.md">许可范围</a></nav>')
        + section("使用、开发与自建", '<p>现行使用说明和开发文档由主仓库统一维护。历史客户端指南按各自版本阅读；源码公开不表示所有候选功能都已发行或完成平台验收。</p><nav class="reading-resources" aria-label="现行源码文档"><a href="' + REPOSITORY + '/tree/main/docs/public">公开使用文档</a><a href="' + REPOSITORY + '/blob/main/docs/technical/development.md">开发指南</a><a href="' + REPOSITORY + '/blob/main/docs/operations/deployment.md">自建与部署</a><a href="' + REPOSITORY + '/blob/main/docs/technical/source-and-licensing.md">第三方来源与许可</a></nav>')
        + section("OpenPanel 对应源码", '<p>银河使用的 OpenPanel 修改版继续遵守 GNU AGPLv3。以下完整对应源码包含固定上游、原许可、依赖锁、修改说明和构建材料；历史制品按原版本保留。</p><dl class="policy-list">'
            + ''.join('<div><dt>' + label + '</dt><dd><a href="/open-source/' + name + '/source.tar.gz">下载完整源码</a> · <a href="/open-source/' + name + '/README.txt">版本与构建说明</a></dd></div>' for name, label in (
                ('openpanel-public2-galaxy-path-memory-20261025-r1', '路径计算内存优化 · 2026-10-25 r1'),
                ('openpanel-public2-galaxy-overview-20261024', '概览时区修正 · 2026-10-24'),
                ('openpanel-public2-galaxy-search-20261023', '搜索图表系列 · 2026-10-23'),
                ('openpanel-public2-galaxy-accounts-20261023', '账户范围分析 · 2026-10-23')))
            + '</dl>'))

    page("/privacy/", "隐私与数据", "在具体内容上选择资料、可见范围和同步，管理设备、导出与删除。",
        intro("资料怎么用，由你决定。", "在分享内容、选择文件或使用同步时，查看真实范围并作选择。已有有效选择会继续使用。")
        + '<nav class="reading-topics" aria-label="隐私说明目录"><a href="#sharing">分享与同步</a><a href="#identity">设备与身份</a><a href="#retention">保留期限</a><a href="#leave">导出与删除</a></nav>'
        + '<div id="sharing">' + section("分享与同步", '<p>选定内容与受众后再分享。连接银河不会上传全部本地工作；模型的私有思维过程也不作为共享材料。</p><p>个人摘要默认保存在本地。开启私有云同步是单独的选择，不会把摘要公开。来源撤销、到期或当前无权访问时，相关片段停止展示。</p>', "/app/account?section=settings&view=work", "管理已同步工作") + '</div>'
        + section("本地记录与上传", '<p>客户端在本地积累工作履历，由你自己的 AI 整理。上传范围可在客户端调整：</p><dl class="policy-list"><div><dt>只存本机 · 默认</dt><dd>不上传工作资料。</dd></div><div><dt>履历概况</dt><dd>所选经历和主要环境概况，不含工作原文与文件。</dd></div><div><dt>工作内容</dt><dd>所选工作的说明、过程摘要和材料。</dd></div><div><dt>完整会话可选</dt><dd>另行启用并选择会话后，才可同步这些会话的原文。</dd></div></dl><p>尚未连接服务时，资料保存在本地。已有有效选择会继续沿用；宿主模型的数据使用按宿主设置处理。</p>')
        + section("在线账户的对外查询", '<p>允许上传不代表允许公开。在线账户单独设置对外查询入口和可见范围，开放查询不会反过来扩大本地上传范围。自己的完整会话归档保持私有。</p>', "/app/account?section=settings", "管理在线账户资料与查询")
        + '<div id="identity">' + section("设备与身份", '<p>本地银河保存你的 ID 和设备控制密钥。关联在线账户时，由当前设备上的银河确认。</p>', "/app/settings/identity?section=account", "管理账户关联") + '</div>'
        + '<section id="retention" class="reading-section"><h2>保留期限</h2><div><dl class="policy-list"><div><dt>房间消息</dt><dd>默认 90 天，可选择 7 天或 30 天；期限变更默认只影响之后的消息。</dd></div><div><dt>普通评论</dt><dd>90 天。</dd></div><div><dt>共享摘要</dt><dd>采用发送时房间的 7 / 30 / 90 天政策。</dd></div><div><dt>个人云摘要</dt><dd>按最后有效更新 30 天清理。更早失效的来源片段先停止读取。</dd></div><div><dt>附件</dt><dd>按该文件的到期时间、所在房间权限和扫描状态读取。</dd></div></dl><p>具体内容以相应页面所示范围和期限为准。已下载或由他人自行保存的副本无法保证远程删除。</p></div></section>'
        + '<div id="leave">' + section("导出与删除", '<p>已同步工作在账户中管理。选定归档的完整会话保持私有，可以阅读、导出、删除或设置自动清理。</p><nav class="reading-resources" aria-label="本人资料管理"><a href="/app/account?section=settings&view=work">已同步工作</a><a href="/app/account?section=settings&view=archives">私有会话</a></nav>') + '</div>'
        + section("本地身份与设备资料", '<p>需要导出本地 ID 对应的服务资料、管理设备或申请删除时，在当前设备连接本地银河后办理。退出在线账户或解除关联不会删除本地身份和履历。</p>', "/app/settings/privacy", "身份资料与设备设置"))

    native_packages = native_install_packages(current)
    platform_links = ''.join(
        f'<div><dt>{label}</dt><dd>' + ' · '.join(
            f'<a href="{escape(native_packages[f"{os}-{arch}"]["archive"], quote=True)}" aria-label="下载 {label} {name}">{name}</a>'
            for arch, name in ARCHITECTURES
        ) + '</dd></div>'
        for os, label in PLATFORMS
    )
    page("/downloads/", "客户端下载", "下载银河 Go 客户端，接入常用的 AI 工具。",
        intro("客户端下载", "把银河接入常用的 AI 工具。")
        + '<nav class="reading-topics" aria-label="客户端入口"><a href="/app/account?section=access">账户中的接入与 AI</a><a href="#client-package">下载与安装</a></nav>'
        + '<section class="download-focus" id="client-package"><div><span class="release-label">正式版 · ' + version
        + '</span><h2>银河 Go 客户端</h2><p>选择与你的系统和处理器匹配的安装包。</p><dl class="release-facts">' + platform_links
        + '</dl><a class="button" href="' + install_guide + '">安装说明</a></div>'
        + '<aside><h3>让 Agent 帮你安装</h3><p>把 Agent 初始化入口交给正在使用的 AI，让它识别环境并完成接入。</p><a class="text-link" href="'
        + '/agent.md">Agent 初始化入口</a><a class="text-link" href="/skills/galaxy.zip" download>下载 Galaxy Skill</a></aside></section>'
        + section("其他安装方式", '<p>官网也提供 npm 离线包和 Linux x64 容器构建材料。macOS 与 ARM64 为交叉构建，实机验收待补。</p>', "/downloads/verification/#additional-packages", "查看其他安装包")
        + section("下载核验与历史版本", '<p>查阅当前发行签名、校验清单和旧版随包指南。</p>', "/downloads/verification/", "发行文件与历史版本"))

    history_links = ''
    if package:
        old_base = escape(native["downloadBase"], quote=True)
        old_version = escape(package["version"])
        old_bundle = escape((native.get("installBundle") or package)["filename"], quote=True)
        old_package = escape(package["filename"], quote=True)
        old_guide = escape(site.get('GUIDE_PAGES', {}).get('installation') or native.get('guides', {}).get('installation', '/archives/public/docs/index.html'), quote=True)
        history_links = (
            f'<p>旧版 {old_version} 的安装包、随版说明和核验资料。</p>'
            f'<nav class="reading-resources" aria-label="旧版发行资料"><a href="{old_base}{old_bundle}">旧版安装包</a>'
            f'<a href="{old_guide}">旧版安装说明</a><a href="{old_base}release.json">旧版清单</a>'
            f'<a href="{old_base}release.jws">旧版签名</a></nav>'
            f'<p><a href="{old_base}{old_package}">原客户端包</a> · {package["bytes"]} 字节 · SHA-256 <code>{escape(package["sha256"])}</code></p>'
        )
    signature_links = ''.join(
        f'<div><dt>{label} {name}</dt><dd>'
        f'<a href="{asset_base}galaxy-native-go-{version}-{os}-{arch}.tgz.jws">签名</a> · '
        f'<a href="{asset_base}galaxy-native-go-{version}-{os}-{arch}.tgz.report.json">核验报告</a></dd></div>'
        for os, label in PLATFORMS for arch, name in ARCHITECTURES
    )
    npm_links = ''.join(
        f'<div><dt>{label}</dt><dd>' + ' · '.join(
            f'<a href="{asset_base}galaxy-native-{os}-{arch}-{version}.tgz">{name}</a>'
            for arch, name in ARCHITECTURES
        ) + '</dd></div>'
        for os, label in PLATFORMS
    )
    page("/downloads/verification/", "下载核验与历史版本", "核对当前发行的校验清单，查阅历史安装资料。",
        intro("下载核验与历史版本", "查阅当前发行的校验文件和旧版本。")
        + '<nav class="reading-topics" aria-label="核验资料目录"><a href="/downloads/">返回客户端下载</a>'
        + '<a href="#release-files">发行文件</a><a href="#additional-packages">其他安装包</a><a href="#past-guides">历史版本</a></nav>'
        + '<div id="release-files">' + section("Go 客户端 " + version,
            '<nav class="reading-resources" aria-label="核验工具">'
            f'<a href="{asset_base}SHA256SUMS.txt" download>SHA-256 校验清单</a>'
            f'<a href="{asset_base}verify-native-client-download.mjs" download>签名验证工具</a>'
            f'<a href="{asset_base}verifier-build.json">验证工具构建信息</a></nav>'
            '<dl class="release-facts">' + signature_links + '</dl>') + '</div>'
        + '<div id="additional-packages">' + section("其他安装包",
            f'<p><a href="{asset_base}galaxy-native-{version}.tgz">npm 启动器</a>'
            f' · <a href="{asset_base}galaxy-native-container-{version}-linux-amd64.tgz">Linux x64 容器构建材料</a></p>'
            '<dl class="release-facts">' + npm_links + '</dl>') + '</div>'
        + '<div id="past-guides">' + section("历史版本", history_links
            + '<nav class="reading-resources" aria-label="历史入口原件"><a href="/archives/public/docs/index.html">旧版文档入口原件</a><a href="/archives/public/downloads/index.html">旧版下载入口原件</a></nav>',
            "/docs/v0.3/installation.md", "其他历史安装说明") + '</div>')

    page("/docs/", "使用说明", "按当前需要查找使用说明与开发资料。",
        intro("需要了解哪一部分？", "从当前要做的事情开始。")
        + section("银河说明书", '<p>了解银河的理念、架构和各模块的使用方法。</p>', "/docs/galaxy/", "打开银河说明书")
        + '<nav class="guide-list" aria-label="使用说明"><a href="/start/"><h2>开始使用</h2><p>直接浏览、注册在线账户，或在本地使用银河。</p>' + '</a>'
        '<a href="/how-it-works/"><h2>找帮助与交流</h2><p>发现经验、参与讨论、继续自己的工作。</p>' + '</a>'
        '<a href="/privacy/"><h2>资料与隐私</h2><p>分享、同步、设备、导出和删除。</p>' + '</a>'
        '<a href="' + install_guide + '"><h2>安装客户端</h2><p>把银河接入所选的 AI 宿主。</p>' + '</a></nav>'
        + (section("浏览与回找", '<p>按主题搜索讨论，继续草稿与阅读，收藏帖子、方法、项目和人物。</p>', site['GUIDE_PAGES']['community'], "社区与收藏说明") if site.get('GUIDE_PAGES', {}).get('community') else '')
        + section("源码与现行文档", '<p>银河主源码已公开，自有代码采用 Apache-2.0。使用、开发与自建资料在主仓库统一维护。</p><nav class="reading-resources" aria-label="源码与现行文档"><a href="/open-source/">源码与许可</a><a href="' + REPOSITORY + '/tree/main/docs/public">完整使用文档</a><a href="' + REPOSITORY + '/blob/main/docs/technical/development.md">开发指南</a><a href="' + REPOSITORY + '/blob/main/docs/operations/deployment.md">自建与部署</a></nav>')
        + section("开发与开放接入", '<p>协议与字段为实际接入提供参考。当前产品入口、版本化接口和旧发行说明各有自己的适用范围。</p>', "/app/builders", "打开建设者入口")
        + '<div class="reading-resources"><a href="/docs/builders-support-v2.md">接口说明</a><a href="/llms.txt">Agent 文档索引</a><a href="/docs/v0.4/overview.md">历史 v0.4 概览</a><a href="/changelog.md">发行记录</a></div>')

    page("/status/", "版本信息", "银河网站、服务与客户端的发行版本。",
         release_status_body(metadata, content_slot))

    page("/404/", "页面未找到", "返回银河，继续浏览或查找内容。",
        '<section class="missing-page"><span aria-hidden="true">404</span><h1>这里没有找到内容。</h1><p>地址可能已经改变，可以继续浏览或搜索。</p><a class="button" href="/app/">回到发现 ' + '</a><a class="text-link" href="/app/community">看看社区</a></section>')
    if not site.get("RUNTIME_DATA"):
        site["write"]("404.html", (out / "404/index.html").read_text(encoding="utf-8"))

    community = metadata.get('webGuides', {}).get('community')
    site["write"]("llms.txt", "# 银河\n\n主源码已公开，银河自有代码采用 Apache-2.0；第三方保留原许可。\n\n- [源码与许可](/open-source/)\n- [GitHub 主仓库](" + REPOSITORY + ")\n- [现行使用文档](" + REPOSITORY + "/tree/main/docs/public)\n- [开发与部署](" + REPOSITORY + "/blob/main/docs/operations/deployment.md)\n- [开始使用](/start/)\n- [使用方式](/how-it-works/)\n- [隐私与数据](/privacy/)\n- [银河说明书](/docs/galaxy/)\n- [Agent 初始化](/agent.md)\n- [Galaxy Skill](/skills/galaxy/SKILL.md)\n- [完整 Skill 包](/skills/galaxy.zip)\n- [客户端安装](" + current["installationUrl"] + ")\n- [宿主支持](" + (REPOSITORY + "/blob/main/docs/public/client-entry.md#宿主有什么差异") + ")\n- [建设者接口](/docs/builders-support-v2.md)\n- [服务与版本记录](/status/)\n" + ("- [社区与收藏](" + community + ")\n" if community else "") + "\n历史版本文档位于 /docs/v0.1/ 至 /docs/v0.4/，按各自日期与发行范围使用。\n")

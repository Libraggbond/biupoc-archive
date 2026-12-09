---
title: D-Link下一代防火墙 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: d-link
product: D-Link
published: '2023-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/y0PQiC9Y1iMpKhB2KcoxFYuTvnJW0oTak7zBUA8Z__2Dd9tAxylkMXEMOd9mFTZyo7iNATOSBd9xucmjtnnJ6hweSV-ep2by01tAWQ
references:
- https://github.com/tzwlhack/Vulnerability/blob/main/D-link%20DSL-2888A%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20(CVE-2020-24581).md
- https://www.anquanke.com/post/id/302053
- https://avd.aliyun.com/detail?id=AVD-2024-5291
- https://www.hkepc.com/22992/D-Link_%E8%88%8A%E6%AC%BE_Router_%E5%AD%98%E5%9C%A8%E5%9A%B4%E9%87%8D%E6%BC%8F%E6%B4%9E_%E7%94%A2%E5%93%81%E5%B7%B2_EOL__%E5%BB%A0%E6%96%B9%E6%8B%92%E7%B5%95%E6%8F%90%E4%BE%9B%E4%BB%BB%E4%BD%95%E8%A3%9C%E4%B8%81%E6%88%96%E6%9B%B4%E6%96%B0
- https://www.iotsec-zone.com/article/355
- https://zhuanlan.zhihu.com/p/608955021
- https://www.hkcert.org/tc/security-bulletin/d-link-routers-remote-code-execution-vulnerability-2
- https://blog.csdn.net/qq_69775412/article/details/138335979
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=5646
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/README.md
- https://thehackernews.com/2026/01/active-exploitation-hits-legacy-d-link.html
- https://www.techradar.com/pro/security/this-critical-severity-flaw-in-d-link-dsl-gateway-devices-could-allow-for-remote-code-execution
- https://securityaffairs.com/186616/hacking/hackers-actively-exploit-critical-rce-flaw-in-legacy-d-link-dsl-routers.html
- https://fieldeffect.com/blog/legacy-d-link-routers-exploited-via-unauthenticated-dns-hijacking
- https://unit42.paloaltonetworks.com/6-new-d-link-vulnerabilities-found-on-home-routers/
- https://supportannouncement.us.dlink.com/security/publication.aspx?name=SAP10411
---

# D-Link下一代防火墙 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y0PQiC9Y1iMpKhB2KcoxFYuTvnJW0oTak7zBUA8Z__2Dd9tAxylkMXEMOd9mFTZyo7iNATOSBd9xucmjtnnJ6hweSV-ep2by01tAWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：D-Link
- **收录日期**：2023-09-11
- **PoC 状态**：Not yet public

## 描述

D-Link是网通设备与解决方案提供商,D-Link现于全球57 国设有120个营运与销售站点，打造数位新丝路，引领全球智能生活；同时也不断创新、挑战自我，屡获德国Red Dot、德国iF Design Award、美国CES Innovation Awards、IoT BreakthroughAwards、TAIWAN Excellence Award等国内/外大奖肯定。在客户心中，D-Link不仅是一家提供网通设备与解决方案的公司。D-Link旗下的下一代防火墙产品存在远程代码执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tzwlhack/Vulnerability/blob/main/D-link%20DSL-2888A%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20(CVE-2020-24581).md
- https://www.anquanke.com/post/id/302053
- https://avd.aliyun.com/detail?id=AVD-2024-5291
- https://www.hkepc.com/22992/D-Link_%E8%88%8A%E6%AC%BE_Router_%E5%AD%98%E5%9C%A8%E5%9A%B4%E9%87%8D%E6%BC%8F%E6%B4%9E_%E7%94%A2%E5%93%81%E5%B7%B2_EOL__%E5%BB%A0%E6%96%B9%E6%8B%92%E7%B5%95%E6%8F%90%E4%BE%9B%E4%BB%BB%E4%BD%95%E8%A3%9C%E4%B8%81%E6%88%96%E6%9B%B4%E6%96%B0
- https://www.iotsec-zone.com/article/355
- https://zhuanlan.zhihu.com/p/608955021
- https://www.hkcert.org/tc/security-bulletin/d-link-routers-remote-code-execution-vulnerability-2
- https://blog.csdn.net/qq_69775412/article/details/138335979
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=5646
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/README.md
- https://thehackernews.com/2026/01/active-exploitation-hits-legacy-d-link.html
- https://www.techradar.com/pro/security/this-critical-severity-flaw-in-d-link-dsl-gateway-devices-could-allow-for-remote-code-execution
- https://securityaffairs.com/186616/hacking/hackers-actively-exploit-critical-rce-flaw-in-legacy-d-link-dsl-routers.html
- https://fieldeffect.com/blog/legacy-d-link-routers-exploited-via-unauthenticated-dns-hijacking
- https://unit42.paloaltonetworks.com/6-new-d-link-vulnerabilities-found-on-home-routers/
- https://supportannouncement.us.dlink.com/security/publication.aspx?name=SAP10411

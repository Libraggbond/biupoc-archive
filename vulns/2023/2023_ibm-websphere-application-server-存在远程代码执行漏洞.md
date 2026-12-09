---
title: IBM WebSphere Application Server 存在远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: IBM WebSphere Application Server
published: '2023-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ztTuw_3aXktPuwV8kkohmS9KGufg01zHYxZCqlzHlLiXF-vJ5IDOrVzHWQMh3H2BSOLZs-6ttZfGj4-g4CSL8DQttv5JQynakrPLwO4CSiuhTltaTUhraPyw
references:
- https://www.secrss.com/articles/51695
- https://zhuanlan.zhihu.com/p/604545043
- https://cloud.tencent.com/developer/article/2549779
- https://www.tenablecloud.cn/plugins/nessus/126052
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/WebSphere/CVE-2020-4276%204362%20IBM%20WebSphere%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.bilibili.com/read/cv21849615/
- https://blog.nsfocus.net/websphere-cve-2020-4450-0605/
- https://www.sentinelone.com/vulnerability-database/cve-2020-4589/
- https://nic.cczu.edu.cn/2023/0216/c1305a317365/page.htm
- https://avd.aliyun.com/detail?id=AVD-2023-23477
- https://www.secevery.com/toBugInfo?id=1811228335834046465
- https://www.anquanke.com/post/id/215563
- https://www.ibm.com/support/pages/security-bulletin-ibm-websphere-application-server-vulnerable-remote-code-execution-cve-2024-35154
- https://www.sentinelone.com/vulnerability-database/cve-2025-36038/
- https://nsfocusglobal.com/websphere-application-server-remote-code-execution-vulnerability-cve-2025-36038/
- https://www.ibm.com/support/pages/security-bulletin-ibm-websphere-application-server-affected-arbitrary-code-execution-cve-2025-36038
---

# IBM WebSphere Application Server 存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ztTuw_3aXktPuwV8kkohmS9KGufg01zHYxZCqlzHlLiXF-vJ5IDOrVzHWQMh3H2BSOLZs-6ttZfGj4-g4CSL8DQttv5JQynakrPLwO4CSiuhTltaTUhraPyw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：IBM WebSphere Application Server
- **收录日期**：2023-02-12
- **PoC 状态**：Not yet public

## 描述

由于WebSphere Application Server对用户输入的数据验证存在缺陷，在特定条件下，未经身份验证的远程攻击者通过构造恶意的序列化数据，最终可实现在目标服务器上任意执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/51695
- https://zhuanlan.zhihu.com/p/604545043
- https://cloud.tencent.com/developer/article/2549779
- https://www.tenablecloud.cn/plugins/nessus/126052
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/WebSphere/CVE-2020-4276%204362%20IBM%20WebSphere%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.bilibili.com/read/cv21849615/
- https://blog.nsfocus.net/websphere-cve-2020-4450-0605/
- https://www.sentinelone.com/vulnerability-database/cve-2020-4589/
- https://nic.cczu.edu.cn/2023/0216/c1305a317365/page.htm
- https://avd.aliyun.com/detail?id=AVD-2023-23477
- https://www.secevery.com/toBugInfo?id=1811228335834046465
- https://www.anquanke.com/post/id/215563
- https://www.ibm.com/support/pages/security-bulletin-ibm-websphere-application-server-vulnerable-remote-code-execution-cve-2024-35154
- https://www.sentinelone.com/vulnerability-database/cve-2025-36038/
- https://nsfocusglobal.com/websphere-application-server-remote-code-execution-vulnerability-cve-2025-36038/
- https://www.ibm.com/support/pages/security-bulletin-ibm-websphere-application-server-affected-arbitrary-code-execution-cve-2025-36038

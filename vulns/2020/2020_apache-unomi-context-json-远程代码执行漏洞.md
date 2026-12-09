---
title: Apache Unomi context.json 远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: apache
product: Apache Unomi
published: '2020-11-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/206AgZ-KuiaM0wBi94IXZ7rIEmwO88I1Xsb6ftYBGIPEuSp9hwV7g4TFL5cq_7_-hmOBUtX5STzvaLWYAuvYysUnDq_UDHbHF-kdfn8
references:
- https://github.com/vulhub/vulhub/blob/master/unomi/CVE-2020-13942/README.zh-cn.md
- https://zhuanlan.zhihu.com/p/405317515
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Apache%20Unomi/Apache%20Unomi%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0-CVE-2020-13942/
- https://www.cnblogs.com/Found404/p/14331006.html
- https://www.sentinelone.com/vulnerability-database/cve-2020-13942/
- https://avd.aliyun.com/detail?id=AVD-2020-13942
- https://unomi.apache.org/security/cve-2020-13942.txt
- https://checkmarx.com/blog/apache-unomi-cve-2020-13942-rce-vulnerabilities-discovered/
- https://www.sysdig.com/blog/cve-2020-13942-uomi
- https://community.f5.com/kb/technicalarticles/apache-unomi-el-injection-remote-code-execution-cve-2020-13942/281597
---

# Apache Unomi context.json 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/206AgZ-KuiaM0wBi94IXZ7rIEmwO88I1Xsb6ftYBGIPEuSp9hwV7g4TFL5cq_7_-hmOBUtX5STzvaLWYAuvYysUnDq_UDHbHF-kdfn8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Apache Unomi
- **收录日期**：2020-11-25
- **PoC 状态**：Not yet public

## 描述

Apache Unomi是一个Java开源数据平台，这是一个Java服务器，旨在管理客户，潜在顾客和访问者的数据，并帮助个性化客户体验。Unomi可用于在非常不同的系统（例如CMS，CRM，问题跟踪器，本机移动应用程序等）中集成个性化和配置文件管理。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/vulhub/vulhub/blob/master/unomi/CVE-2020-13942/README.zh-cn.md
- https://zhuanlan.zhihu.com/p/405317515
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Apache%20Unomi/Apache%20Unomi%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0-CVE-2020-13942/
- https://www.cnblogs.com/Found404/p/14331006.html
- https://www.sentinelone.com/vulnerability-database/cve-2020-13942/
- https://avd.aliyun.com/detail?id=AVD-2020-13942
- https://unomi.apache.org/security/cve-2020-13942.txt
- https://checkmarx.com/blog/apache-unomi-cve-2020-13942-rce-vulnerabilities-discovered/
- https://www.sysdig.com/blog/cve-2020-13942-uomi
- https://community.f5.com/kb/technicalarticles/apache-unomi-el-injection-remote-code-execution-cve-2020-13942/281597

---
title: SAP Solution Manager EemAdmin 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: sap
product: SAP Solution Manager
published: '2020-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b4A6suDX0ji7-SQHJgiey28leBN0u85Su_w-vE8CTtyrkpxNSHioxV4QrxjH9GWAtZonMYsjCT6i2mLKXG4jn1DhGU2qK9hiyfADpYHBBksY
references:
- https://github.com/WardWiener/vulstack/blob/main/intelligence/SAP%20Solution%20Manager%20EemAdmin%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2020-6207%EF%BC%89.md
- https://www.aliyun.com/notice/116656
- https://www.safedog.cn/news.html?id=4806
- https://aqzt.com/12018.html
- https://zone.ci/aliyun/ali_nvd/121261.html
- https://cn-sec.com/archives/254856.html
- https://vulners.com/nuclei/NUCLEI:CVE-2020-6207
- https://www.secrss.com/articles/28939
- https://onapsis.com/security-advisories/unauthenticated-rce-sap-smd-agents-through-sap-solman/
- https://github.com/Onapsis/vulnerability_advisories/blob/main/2021/CVE-2020-6207/ONAPSIS-2021-0001-Unauthenticated_RCE_in_SAP_SMD_Agents_through_SAP_SolMan.md
- https://www.sxxdckj.com/cms/a/SAP-Solution-Manager-yuan-cheng-dai-ma-zhi-xing-lou-dong.html
- https://www.sangfor.com/blog/cybersecurity/sap-solution-manager-remote-code-execution-vulnerability-cve-2020-6207
- https://nvd.nist.gov/vuln/detail/CVE-2020-6207
- https://www.rapid7.com/db/modules/exploit/multi/sap/cve_2020_6207_solman_rs/
- https://thehackernews.com/2021/01/beware-fully-functional-released-online.html
---

# SAP Solution Manager EemAdmin 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b4A6suDX0ji7-SQHJgiey28leBN0u85Su_w-vE8CTtyrkpxNSHioxV4QrxjH9GWAtZonMYsjCT6i2mLKXG4jn1DhGU2qK9hiyfADpYHBBksY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：SAP Solution Manager
- **收录日期**：2020-03-11
- **PoC 状态**：Not yet public

## 描述

SAP Solution Manager是德国思爱普（SAP）公司的一套集系统监控、SAP支持桌面、自助服务、ASAP实施等多个功能为一体的系统管理平台。该平台可以帮助客户建立SAP解决方案的生命周期管理，并提供系统监控、远程支持服务和SAP产品组件升级等功能。 SAP Solution Manager (User Experience Monitoring) 7.2版本中存在安全漏洞，该漏洞源于程序没有对服务进行任意的身份验证。攻击者可利用该漏洞入侵所有连接Solution Manager的SMDAgents。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/WardWiener/vulstack/blob/main/intelligence/SAP%20Solution%20Manager%20EemAdmin%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%EF%BC%88CVE-2020-6207%EF%BC%89.md
- https://www.aliyun.com/notice/116656
- https://www.safedog.cn/news.html?id=4806
- https://aqzt.com/12018.html
- https://zone.ci/aliyun/ali_nvd/121261.html
- https://cn-sec.com/archives/254856.html
- https://vulners.com/nuclei/NUCLEI:CVE-2020-6207
- https://www.secrss.com/articles/28939
- https://onapsis.com/security-advisories/unauthenticated-rce-sap-smd-agents-through-sap-solman/
- https://github.com/Onapsis/vulnerability_advisories/blob/main/2021/CVE-2020-6207/ONAPSIS-2021-0001-Unauthenticated_RCE_in_SAP_SMD_Agents_through_SAP_SolMan.md
- https://www.sxxdckj.com/cms/a/SAP-Solution-Manager-yuan-cheng-dai-ma-zhi-xing-lou-dong.html
- https://www.sangfor.com/blog/cybersecurity/sap-solution-manager-remote-code-execution-vulnerability-cve-2020-6207
- https://nvd.nist.gov/vuln/detail/CVE-2020-6207
- https://www.rapid7.com/db/modules/exploit/multi/sap/cve_2020_6207_solman_rs/
- https://thehackernews.com/2021/01/beware-fully-functional-released-online.html

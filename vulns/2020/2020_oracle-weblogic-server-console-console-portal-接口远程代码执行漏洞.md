---
title: Oracle WebLogic Server /console/console.portal 接口远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: oracle
product: Oracle
published: '2020-10-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3S5wG-sNohsg1ZhVX4_wnBeCP_kmx0pbohAQv1f-TmvsC0Tm_w5_Omo7HL0keFz08LEMEy21tWCaQ2kkhgPTWs6_aRayZL7mf1qpldCHkVQMyStNwnFSAJAV2s_VF8B2Ww
references:
- https://stack.chaitin.com/vuldb/detail/df9ef60c-7f80-4dc8-a3d7-2df558159046
- https://www.cnblogs.com/backlion/p/13951858.html
- https://avd.aliyun.com/detail?id=AVD-2020-14883
- https://blog.csdn.net/hackzkaq/article/details/113878055
- https://www.anquanke.com/post/id/221752
- https://www.ksyun.com/cms/notice/179.html
- https://red.y1ng.org/0x3_%E5%88%9D%E5%A7%8B%E8%AE%BF%E9%97%AE/T1190-CVE-2020-14882-Weblogic%20Console%20HTTP%20%E5%8D%8F%E8%AE%AE%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.tencentcloud.com/zh/document/product/627/47898
- https://cloud.tencent.com/developer/article/2168616
- https://www.sentinelone.com/vulnerability-database/cve-2020-14882/
- https://www.oracle.com/security-alerts/cpuoct2020.html
- https://github.com/jas502n/CVE-2020-14882
- https://www.rapid7.com/blog/post/2020/10/29/oracle-weblogic-unauthenticated-complete-takeover-cve-2020-14882-what-you-need-to-know/
- https://pentest-tools.com/blog/detect-exploit-oracle-weblogic-rce-2020
- https://www.exploit-db.com/exploits/49479
---

# Oracle WebLogic Server /console/console.portal 接口远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3S5wG-sNohsg1ZhVX4_wnBeCP_kmx0pbohAQv1f-TmvsC0Tm_w5_Omo7HL0keFz08LEMEy21tWCaQ2kkhgPTWs6_aRayZL7mf1qpldCHkVQMyStNwnFSAJAV2s_VF8B2Ww) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Oracle
- **收录日期**：2020-10-21
- **PoC 状态**：Not yet public

## 描述

Oracle Fusion Middleware 的 Oracle WebLogic Server 产品（组件：控制台）中存在漏洞。受影响的受支持版本为 10.3.6.0.0、12.1.3.0.0、12.2.1.3.0、12.2.1.4.0 和 14.1.1.0.0。易于利用的漏洞允许通过 HTTP 进行网络访问的高权限攻击者破坏 Oracle WebLogic Server。成功攻击此漏洞可能会导致 Oracle WebLogic Server 被接管。 CVSS 3.1 基本分数 7.2（机密性、完整性和可用性影响）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/df9ef60c-7f80-4dc8-a3d7-2df558159046
- https://www.cnblogs.com/backlion/p/13951858.html
- https://avd.aliyun.com/detail?id=AVD-2020-14883
- https://blog.csdn.net/hackzkaq/article/details/113878055
- https://www.anquanke.com/post/id/221752
- https://www.ksyun.com/cms/notice/179.html
- https://red.y1ng.org/0x3_%E5%88%9D%E5%A7%8B%E8%AE%BF%E9%97%AE/T1190-CVE-2020-14882-Weblogic%20Console%20HTTP%20%E5%8D%8F%E8%AE%AE%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.tencentcloud.com/zh/document/product/627/47898
- https://cloud.tencent.com/developer/article/2168616
- https://www.sentinelone.com/vulnerability-database/cve-2020-14882/
- https://www.oracle.com/security-alerts/cpuoct2020.html
- https://github.com/jas502n/CVE-2020-14882
- https://www.rapid7.com/blog/post/2020/10/29/oracle-weblogic-unauthenticated-complete-takeover-cve-2020-14882-what-you-need-to-know/
- https://pentest-tools.com/blog/detect-exploit-oracle-weblogic-rce-2020
- https://www.exploit-db.com/exploits/49479

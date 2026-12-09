---
title: Apache Struts2 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: apache
product: Apache Struts2
published: '2023-12-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SGJ1zXRnGIBSTeRs45I8rsTHpThT2760b13Rq1Vr5zJvfCAOtFuyermGxWf-aiVngpv1BNPrpxR30Vkj
references:
- https://cwiki.apache.org/confluence/display/WW/S2-067
- https://y4tacker.github.io/2024/12/16/year/2024/12/Apache-Struts2-%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E9%80%BB%E8%BE%91%E7%BB%95%E8%BF%87-CVE-2024-53677-S2-067/
- https://zhuanlan.zhihu.com/p/15721986818
- https://cloud.tencent.com/developer/article/2480487
- https://nvd.nist.gov/vuln/detail/CVE-2024-53677
- https://blog.nsfocus.net/apache-strutss2-067cve-2024-53677/
- https://www.secrss.com/articles/73440
- https://github.com/EQSTLab/CVE-2024-53677
- https://blog.qualys.com/vulnerabilities-threat-research/2024/12/16/critical-apache-struts-file-upload-vulnerability-cve-2024-53677-risks-implications-and-enterprise-countermeasures
- https://www.dynatrace.com/news/blog/the-anatomy-of-broken-apache-struts-2-a-technical-deep-dive-into-cve-2024-53677/
---

# Apache Struts2 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SGJ1zXRnGIBSTeRs45I8rsTHpThT2760b13Rq1Vr5zJvfCAOtFuyermGxWf-aiVngpv1BNPrpxR30Vkj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：Apache Struts2
- **收录日期**：2023-12-08
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）基金会的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。 Apache Struts 存在安全漏洞，该漏洞源于file upload参数存在路径遍历漏洞。攻击者可利用该漏洞上传恶意文件并执行远程代码。受影响的产品和版本：Apache Struts 2.0.0至2.5.32版本，6.0.0至6.3.0.1版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cwiki.apache.org/confluence/display/WW/S2-067
- https://y4tacker.github.io/2024/12/16/year/2024/12/Apache-Struts2-%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E9%80%BB%E8%BE%91%E7%BB%95%E8%BF%87-CVE-2024-53677-S2-067/
- https://zhuanlan.zhihu.com/p/15721986818
- https://cloud.tencent.com/developer/article/2480487
- https://nvd.nist.gov/vuln/detail/CVE-2024-53677
- https://blog.nsfocus.net/apache-strutss2-067cve-2024-53677/
- https://www.secrss.com/articles/73440
- https://github.com/EQSTLab/CVE-2024-53677
- https://blog.qualys.com/vulnerabilities-threat-research/2024/12/16/critical-apache-struts-file-upload-vulnerability-cve-2024-53677-risks-implications-and-enterprise-countermeasures
- https://www.dynatrace.com/news/blog/the-anatomy-of-broken-apache-struts-2-a-technical-deep-dive-into-cve-2024-53677/

---
title: Apache Struts 安全漏洞
cve: ''
severity: 严重
type: 其他
vendor: apache
product: Apache Struts
published: '2024-12-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eirKbIAGAJ-iHuWHbzVu94w96xu0MkP2-MTxq08fQLTK3PNqQTNXY0lNv3Ohq-amhQqj
references:
- https://struts.apache.org/security/
- https://nvd.nist.gov/vuln/detail/CVE-2024-53677
- https://cwiki.apache.org/confluence/display/WW/S2-067
- https://www.secrss.com/articles/86949
- https://zhuanlan.zhihu.com/p/15721986818
- https://nvd.nist.gov/vuln/detail/CVE-2025-68493
- https://baike.baidu.com/item/struts2%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E/8277162
- https://blog.qualys.com/vulnerabilities-threat-research/2024/12/16/critical-apache-struts-file-upload-vulnerability-cve-2024-53677-risks-implications-and-enterprise-countermeasures
- https://www.cnblogs.com/mt0u/p/16138615.html
- https://nvd.nist.gov/vuln/detail/CVE-2017-5638
---

# Apache Struts 安全漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eirKbIAGAJ-iHuWHbzVu94w96xu0MkP2-MTxq08fQLTK3PNqQTNXY0lNv3Ohq-amhQqj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Apache Struts
- **收录日期**：2024-12-11
- **PoC 状态**：Not yet public

## 描述

攻击者可以操纵文件上传参数，从而启用路径遍历，在某些情况下，这可能导致上传恶意文件，进而可以用于执行远程代码执行攻击（不使用 FileUploadInterceptor 的应用程序是安全的）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://struts.apache.org/security/
- https://nvd.nist.gov/vuln/detail/CVE-2024-53677
- https://cwiki.apache.org/confluence/display/WW/S2-067
- https://www.secrss.com/articles/86949
- https://zhuanlan.zhihu.com/p/15721986818
- https://nvd.nist.gov/vuln/detail/CVE-2025-68493
- https://baike.baidu.com/item/struts2%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E/8277162
- https://blog.qualys.com/vulnerabilities-threat-research/2024/12/16/critical-apache-struts-file-upload-vulnerability-cve-2024-53677-risks-implications-and-enterprise-countermeasures
- https://www.cnblogs.com/mt0u/p/16138615.html
- https://nvd.nist.gov/vuln/detail/CVE-2017-5638

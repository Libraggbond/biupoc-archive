---
title: Apache Solr 身份认证绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: apache
product: Apache Solr
published: '2024-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5K2qtLzBUnxRuaLuerSq3GSr15c0BllcxjM_XoTyAmECpLQzFqFv1cHaQOq0YMvn6rvQOBNPri8XHKYi8o71
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-45216
- https://solr.apache.org/security.html#cve-2024-45216-apache-solr-authentication-bypass-possible-using-a-fake-url-path-ending
- https://github.com/adysec/POC/blob/main/wpoc/Apache/Apache-Solr%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E5%AF%BC%E8%87%B4%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0(CVE-2024-45216).md
- https://xxh.ahut.edu.cn/info/1443/2122.htm
- https://www.secrss.com/articles/71286
- https://www.venustech.com.cn/new_type/aqtg/20241016/27966.html
- https://juejin.cn/post/7438820252011249715
- https://www.sentinelone.com/vulnerability-database/cve-2024-45216/
- https://www.tenable.com/plugins/was/114496
- https://solr.apache.org/security.html
---

# Apache Solr 身份认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5K2qtLzBUnxRuaLuerSq3GSr15c0BllcxjM_XoTyAmECpLQzFqFv1cHaQOq0YMvn6rvQOBNPri8XHKYi8o71) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：Apache Solr
- **收录日期**：2024-10-28
- **PoC 状态**：Not yet public

## 描述

Apache Solr是美国阿帕奇（Apache）基金会的一款基于Lucene（一款全文搜索引擎）的搜索服务器。该产品支持层面搜索、垂直搜索、高亮显示搜索结果等。 Apache Solr 5.3.0至8.11.4之前版本和9.0.0至9.7.0之前版本存在安全漏洞，该漏洞源于存在身份验证不当漏洞，从而可使用虚假URL路径结尾绕过身份验证。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-45216
- https://solr.apache.org/security.html#cve-2024-45216-apache-solr-authentication-bypass-possible-using-a-fake-url-path-ending
- https://github.com/adysec/POC/blob/main/wpoc/Apache/Apache-Solr%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E5%AF%BC%E8%87%B4%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0(CVE-2024-45216).md
- https://xxh.ahut.edu.cn/info/1443/2122.htm
- https://www.secrss.com/articles/71286
- https://www.venustech.com.cn/new_type/aqtg/20241016/27966.html
- https://juejin.cn/post/7438820252011249715
- https://www.sentinelone.com/vulnerability-database/cve-2024-45216/
- https://www.tenable.com/plugins/was/114496
- https://solr.apache.org/security.html

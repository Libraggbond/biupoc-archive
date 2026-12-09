---
title: Apache Solr 8.1.1和8.2.0版本 JMX服务远程代码执行漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: apache
product: Apache Solr
published: '2019-11-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i7CwE0g8a7YMTRGN3clss_dgWQDDYs-46EPicJJBA0F5Yx81SoZ4_0Dt_gm903-rgx3bjvdAlmgcbfxT42IcuPnpSoC7b2OcaYlpBJAuKq_V7K7NooOTpqNAtmM
references:
- https://www.cnblogs.com/null1433/p/12723729.html
- https://www.anquanke.com/post/id/193208
- https://github.com/hktalent/MyDocs/blob/main/Apache%20Solr%20JMX%E6%9C%8D%E5%8A%A1%20RCE%20CVE-2019-12409.md
- https://blog.csdn.net/ll_515/article/details/128739785
- https://cloud.tencent.com/developer/article/1541836
- https://www.tenablecloud.cn/plugins/nessus/132315
- https://blog.nsfocus.net/cve-2019-12409/
- https://avd.aliyun.com/detail?id=AVD-2019-12409
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Apache%20Solr/%EF%BC%88CVE-2019-12409%EF%BC%89Apache%20Solr%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/Sylon/p/11927518.html
- https://nvd.nist.gov/vuln/detail/CVE-2019-12409
- https://www.rapid7.com/db/vulnerabilities/apache-solr-cve-2019-12409/
- https://github.com/jas502n/CVE-2019-12409
- https://issues.apache.org/jira/browse/SOLR-13647
- https://www.tenable.com/cve/CVE-2019-12409
---

# Apache Solr 8.1.1和8.2.0版本 JMX服务远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i7CwE0g8a7YMTRGN3clss_dgWQDDYs-46EPicJJBA0F5Yx81SoZ4_0Dt_gm903-rgx3bjvdAlmgcbfxT42IcuPnpSoC7b2OcaYlpBJAuKq_V7K7NooOTpqNAtmM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：Apache Solr
- **收录日期**：2019-11-19
- **PoC 状态**：Not yet public

## 描述

Apache Solr是美国阿帕奇（Apache）软件基金会的一款基于Lucene（一款全文搜索引擎）的搜索服务器。该产品支持层面搜索、垂直搜索、高亮显示搜索结果等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/null1433/p/12723729.html
- https://www.anquanke.com/post/id/193208
- https://github.com/hktalent/MyDocs/blob/main/Apache%20Solr%20JMX%E6%9C%8D%E5%8A%A1%20RCE%20CVE-2019-12409.md
- https://blog.csdn.net/ll_515/article/details/128739785
- https://cloud.tencent.com/developer/article/1541836
- https://www.tenablecloud.cn/plugins/nessus/132315
- https://blog.nsfocus.net/cve-2019-12409/
- https://avd.aliyun.com/detail?id=AVD-2019-12409
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Apache%20Solr/%EF%BC%88CVE-2019-12409%EF%BC%89Apache%20Solr%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://www.cnblogs.com/Sylon/p/11927518.html
- https://nvd.nist.gov/vuln/detail/CVE-2019-12409
- https://www.rapid7.com/db/vulnerabilities/apache-solr-cve-2019-12409/
- https://github.com/jas502n/CVE-2019-12409
- https://issues.apache.org/jira/browse/SOLR-13647
- https://www.tenable.com/cve/CVE-2019-12409

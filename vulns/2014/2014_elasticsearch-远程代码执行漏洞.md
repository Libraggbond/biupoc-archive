---
title: Elasticsearch 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: elasticsearch
product: Elasticsearch
published: '2014-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f1AQLkiYvzoQAxF25j2xCe-KX1Xrm5BqZtYHtBP5kNhqgwYLJbwden3eakO9PutxIHX8ZJHcxEADanH9uWDAuiE
references:
- https://nvd.nist.gov/vuln/detail/CVE-2015-1427
- https://nvd.nist.gov/vuln/detail/CVE-2014-3120
- https://github.com/hmiaooo/WooYun/blob/master/ElasticSearch%20Groovy%E8%84%9A%E6%9C%AC%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%EF%BC%88CVE-2015-1427%EF%BC%89.html
- https://blog.csdn.net/GG_BOND01/article/details/150918356
- https://blog.nsfocus.net/elasticsearch-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%EF%BC%88cve-2015-1427%EF%BC%89%E9%AB%98%E7%BA%A7%E5%88%A9%E7%94%A8%E6%96%B9%E6%B3%95/
- https://developer.aliyun.com/article/6089
- https://stack.chaitin.com/vuldb/detail/8df50ac1-428e-4912-b8cc-c1c01848e0dc
- https://www.cnblogs.com/TWX521/p/17916224.html
- https://iswin.org/2015/03/04/Elasticsearch-Groovy-remote-code-execution/
- https://www.exploit-db.com/exploits/33370
- https://jordan-wright.com/blog/2015/03/08/elasticsearch-rce-vulnerability-cve-2015-1427/
- https://www.rapid7.com/db/modules/exploit/multi/elasticsearch/search_groovy_script/
- https://www.rapid7.com/db/modules/exploit/multi/elasticsearch/script_mvel_rce/
---

# Elasticsearch 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f1AQLkiYvzoQAxF25j2xCe-KX1Xrm5BqZtYHtBP5kNhqgwYLJbwden3eakO9PutxIHX8ZJHcxEADanH9uWDAuiE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Elasticsearch
- **收录日期**：2014-07-29
- **PoC 状态**：Not yet public

## 描述

Elasticsearch用的脚本引擎是MVEL，该引擎的默认配置打开了动态脚本功能，导致攻击者可以利用工具执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2015-1427
- https://nvd.nist.gov/vuln/detail/CVE-2014-3120
- https://github.com/hmiaooo/WooYun/blob/master/ElasticSearch%20Groovy%E8%84%9A%E6%9C%AC%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%EF%BC%88CVE-2015-1427%EF%BC%89.html
- https://blog.csdn.net/GG_BOND01/article/details/150918356
- https://blog.nsfocus.net/elasticsearch-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90%EF%BC%88cve-2015-1427%EF%BC%89%E9%AB%98%E7%BA%A7%E5%88%A9%E7%94%A8%E6%96%B9%E6%B3%95/
- https://developer.aliyun.com/article/6089
- https://stack.chaitin.com/vuldb/detail/8df50ac1-428e-4912-b8cc-c1c01848e0dc
- https://www.cnblogs.com/TWX521/p/17916224.html
- https://iswin.org/2015/03/04/Elasticsearch-Groovy-remote-code-execution/
- https://www.exploit-db.com/exploits/33370
- https://jordan-wright.com/blog/2015/03/08/elasticsearch-rce-vulnerability-cve-2015-1427/
- https://www.rapid7.com/db/modules/exploit/multi/elasticsearch/search_groovy_script/
- https://www.rapid7.com/db/modules/exploit/multi/elasticsearch/script_mvel_rce/

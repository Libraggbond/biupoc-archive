---
title: Apache Solr 远程代码执行漏洞(CNVD-2023-27598)
cve: ''
severity: 严重
type: 远程代码执行
vendor: apache
product: Apache Solr
published: '2023-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uN7_jMGW2USJOfYiNVVkySlIrmQnlKVsdvpBdV1uuixEYnNZQSzebqB6p-Y1SkQF0i7AdOw0ofRj37re1vC16nNYvP11YHRwPD4qlbqewfw
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-Solr-%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2023-27598.md
- https://blog.nsfocus.net/apache-solrcnvd-2023-27598/
- https://sites.lynu.edu.cn/xxhzx/info/1165/1269.htm
- https://www.secrss.com/articles/53770
- https://cloud.tencent.com/developer/article/2273068
- https://mvip.tophant.com/detail/1647767405675548672
- https://qkl.seebug.org/vuldb/ssvid-99670
- https://cn-sec.com/archives/1673021.html
- https://avd.aliyun.com/detail?id=AVD-2023-1662710
- https://nsfocusglobal.com/apache-solr-remote-code-execution-vulnerability-cnvd-2023-27598-notice/
- https://github.com/pupil857/Solr-Exploit
---

# Apache Solr 远程代码执行漏洞(CNVD-2023-27598)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uN7_jMGW2USJOfYiNVVkySlIrmQnlKVsdvpBdV1uuixEYnNZQSzebqB6p-Y1SkQF0i7AdOw0ofRj37re1vC16nNYvP11YHRwPD4qlbqewfw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Solr
- **收录日期**：2023-04-14
- **PoC 状态**：Not yet public

## 描述

Apache Solr 的stream.url功能存在SSRF漏洞。攻击者可通过构建恶意请求来读取Solr服务器上的文件或发起内网请求,结合其他相关特性，可造成远程代码执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-Solr-%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-2023-27598.md
- https://blog.nsfocus.net/apache-solrcnvd-2023-27598/
- https://sites.lynu.edu.cn/xxhzx/info/1165/1269.htm
- https://www.secrss.com/articles/53770
- https://cloud.tencent.com/developer/article/2273068
- https://mvip.tophant.com/detail/1647767405675548672
- https://qkl.seebug.org/vuldb/ssvid-99670
- https://cn-sec.com/archives/1673021.html
- https://avd.aliyun.com/detail?id=AVD-2023-1662710
- https://nsfocusglobal.com/apache-solr-remote-code-execution-vulnerability-cnvd-2023-27598-notice/
- https://github.com/pupil857/Solr-Exploit

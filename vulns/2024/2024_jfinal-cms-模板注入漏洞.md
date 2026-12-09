---
title: Jfinal CMS 模板注入漏洞
cve: ''
severity: 高危
type: SSTI
vendor: ''
product: JFinal
published: '2024-12-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VejHH1HBQcqNGkujmQUyOVh0CmXaNzsJ2MBb4xjsvcNpkCCLdXP0RsbDB3Bgntz1_CmCol5LPXU
references:
- https://www.secevery.com/toBugInfo?id=1871751443843432450
- https://zone.huoxian.cn/d/2763-jfinal-cms
- https://blog.csdn.net/Lucker_YYY/article/details/142925927
- https://p1n93r.github.io/post/code_audit/jfinal_enjoy_template_engine%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E7%BB%95%E8%BF%87%E5%88%86%E6%9E%90/
- https://github.com/advisories/GHSA-cgmm-c2m9-ff7r
- https://avd.aliyun.com/detail?id=AVD-2022-30500
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-79739
- https://cloud.tencent.com/developer/article/2171468
---

# Jfinal CMS 模板注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VejHH1HBQcqNGkujmQUyOVh0CmXaNzsJ2MBb4xjsvcNpkCCLdXP0RsbDB3Bgntz1_CmCol5LPXU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SSTI
- **影响产品**：JFinal
- **收录日期**：2024-12-25
- **PoC 状态**：Not yet public

## 描述

SSRF漏洞，即服务器端请求伪造漏洞，是由于服务器端应用程序在处理客户端请求时，未正确验证和过滤URL参数，导致攻击者可以通过构造特定的URL参数，使服务器发起到内部网络或本地的请求。这种漏洞允许攻击者获取内部服务的敏感信息，执行内部网络扫描，甚至可能触发内部服务的漏洞，造成严重的安全威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1871751443843432450
- https://zone.huoxian.cn/d/2763-jfinal-cms
- https://blog.csdn.net/Lucker_YYY/article/details/142925927
- https://p1n93r.github.io/post/code_audit/jfinal_enjoy_template_engine%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E7%BB%95%E8%BF%87%E5%88%86%E6%9E%90/
- https://github.com/advisories/GHSA-cgmm-c2m9-ff7r
- https://avd.aliyun.com/detail?id=AVD-2022-30500
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-79739
- https://cloud.tencent.com/developer/article/2171468

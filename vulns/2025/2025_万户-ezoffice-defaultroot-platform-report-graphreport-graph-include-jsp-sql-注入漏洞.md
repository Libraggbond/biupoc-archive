---
title: 万户 ezOFFICE /defaultroot/platform/report/graphreport/graph_include.jsp SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注,两高一弱2025
vendor: 万户
product: 万户ezOFFICE
published: '2025-08-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hDc2Ak_AV6XEyvnLNU5jGQR3AvyH0i5pgUuigLAn1SgfyaNCvbzQ3VNUX6QHcAB0_4goVdKT7Hhlt9KmzxJDhkJco0xv7e-lbXQ1B4Akq-qEcrdOaH6y2g2xmwmKNC-AuXPe6P3eUCSQ-Q
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E7%B3%BB%E7%BB%9Fgraph_include.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3055005.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/wanhu/wanhu-ezoffice-graph-include-sqli.yaml
- https://blog.csdn.net/mashiro_hibiki/article/details/143382868
- https://cn-sec.com/archives/3066492.html
---

# 万户 ezOFFICE /defaultroot/platform/report/graphreport/graph_include.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hDc2Ak_AV6XEyvnLNU5jGQR3AvyH0i5pgUuigLAn1SgfyaNCvbzQ3VNUX6QHcAB0_4goVdKT7Hhlt9KmzxJDhkJco0xv7e-lbXQ1B4Akq-qEcrdOaH6y2g2xmwmKNC-AuXPe6P3eUCSQ-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注,两高一弱2025
- **影响产品**：万户ezOFFICE
- **收录日期**：2025-08-21
- **PoC 状态**：Not yet public

## 描述

万户 ezOFFICE 是一款广泛应用于企业办公自动化（OA）系统的软件。该系统中的 graph_include.jsp 文件存在SQL注入漏洞，攻击者可以通过构造恶意请求，利用该漏洞获取数据库中的敏感信息，甚至可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E7%B3%BB%E7%BB%9Fgraph_include.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3055005.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/wanhu/wanhu-ezoffice-graph-include-sqli.yaml
- https://blog.csdn.net/mashiro_hibiki/article/details/143382868
- https://cn-sec.com/archives/3066492.html

---
title: 华天动力-OA /OAapp/bfapp/buffalo/hrApplicationFormService 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露,两高一弱
vendor: 华天动力
product: 华天动力
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jiaIWgmw1EVaoVRfaD8S7DTjK-AOj8A-YPktpWOSZh7K_N0a9i3KHs-JDq9hhj9FYZTrSlH8t3qb2KP-SQ9Ozxgo8MRjz1X3VUP5EyH1YMgWSpYClFoSXQI0lZ4YnyufRO7eU-Qmsw
references:
- https://www.anquan114.com/archives/953
- https://buaq.net/go-214416.html
- https://github.com/zan8in/pocwiki/blob/main/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9BOA%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2023-02782
- https://stack.chaitin.com/vuldb/detail/367edaa1-af7e-4e3d-92bf-c3509b2fc1d8
---

# 华天动力-OA /OAapp/bfapp/buffalo/hrApplicationFormService 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jiaIWgmw1EVaoVRfaD8S7DTjK-AOj8A-YPktpWOSZh7K_N0a9i3KHs-JDq9hhj9FYZTrSlH8t3qb2KP-SQ9Ozxgo8MRjz1X3VUP5EyH1YMgWSpYClFoSXQI0lZ4YnyufRO7eU-Qmsw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露,两高一弱
- **影响产品**：华天动力
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

华天动力OA系统是一款以技术领先著称的协同软件产品，拥有协同平台、工作流和智能报表三大核心技术。该系统中的hrApplicationFormService服务存在信息泄露漏洞，攻击者可以通过发送特定的POST请求，利用该漏洞获取敏感信息，如用户列表等。该漏洞可能导致敏感数据泄露，影响企业内部信息安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquan114.com/archives/953
- https://buaq.net/go-214416.html
- https://github.com/zan8in/pocwiki/blob/main/%E5%8D%8E%E5%A4%A9%E5%8A%A8%E5%8A%9BOA%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2023-02782
- https://stack.chaitin.com/vuldb/detail/367edaa1-af7e-4e3d-92bf-c3509b2fc1d8

---
title: 天锐绿盾审批系统 /trwfe/user/findUserPage.do 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U6UVSsJpdsGjHpQPvgaOiKd6H2GmIMOOPIdpf4zvJjVJjyE2_LXjzXEQ_Xslv5D-1t6ktEumrTgWOR4My23vUWGWMYLxNSak8J4JYgOQiOk_mVWaZmYu97_JhkRLO1Pq0PU
references:
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
- https://zone.ci/aliyun/ali_nonvd/371272.html
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://cn-sec.com/archives/5043905.html
- https://mrxn.net/jswz/trwfe-findUserPage-sqli.html
- https://cn-sec.com/archives/4441500.html
- https://www.gm7.org/archives/45668
- https://mrxn.net/jswz/trwfe-data-leak.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25622
---

# 天锐绿盾审批系统 /trwfe/user/findUserPage.do 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U6UVSsJpdsGjHpQPvgaOiKd6H2GmIMOOPIdpf4zvJjVJjyE2_LXjzXEQ_Xslv5D-1t6ktEumrTgWOR4My23vUWGWMYLxNSak8J4JYgOQiOk_mVWaZmYu97_JhkRLO1Pq0PU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统中存在一个信息泄露漏洞，攻击者可以通过访问特定的URL路径/trwfe/user/findUserPage.do获取系统用户信息。该漏洞可能导致敏感用户数据泄露，包括但不限于用户名、密码等个人信息。&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-1731013
- https://zone.ci/aliyun/ali_nonvd/371272.html
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://cn-sec.com/archives/5043905.html
- https://mrxn.net/jswz/trwfe-findUserPage-sqli.html
- https://cn-sec.com/archives/4441500.html
- https://www.gm7.org/archives/45668
- https://mrxn.net/jswz/trwfe-data-leak.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25622

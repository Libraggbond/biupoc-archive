---
title: 天锐绿盾审批系统 /trwfe/service/../ws/identity/user/sysadmin 信息泄露漏洞
cve: ''
severity: 高危
type: HW-2025,信息泄露
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2025-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9TbR3Ft7HM4Ztr6jgTWtQG-wJnnWmilVz1SsA40k2I-ymbxlfgMvhZsjOiVmeN0LKJpqk1YjT6SLMK8SFXEPnOwKydtXUmeVmrIlXJio9ylb-olJJftvbYgXjwwDUI32zrJMOuNcbuW6ORfxH9SriPzb
references:
- https://nosec.org/m/share/5908.html
- https://github.com/kk12-30/2025hvv
- https://www.tutusec.com/topics/2025%E7%89%B9%E6%AE%8A%E6%B4%BB%E5%8A%A8%E6%83%85%E6%8A%A5/page/2?orderby=like
- https://cn-sec.com/archives/4313159.html
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
- https://zone.ci/aliyun/ali_nonvd/371272.html
- https://www.tutusec.com/category/%E6%BC%8F%E6%B4%9E%E6%83%85%E6%8A%A5?orderby=like
---

# 天锐绿盾审批系统 /trwfe/service/../ws/identity/user/sysadmin 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9TbR3Ft7HM4Ztr6jgTWtQG-wJnnWmilVz1SsA40k2I-ymbxlfgMvhZsjOiVmeN0LKJpqk1YjT6SLMK8SFXEPnOwKydtXUmeVmrIlXJio9ylb-olJJftvbYgXjwwDUI32zrJMOuNcbuW6ORfxH9SriPzb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：HW-2025,信息泄露
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2025-07-29
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统是一款用于企业信息安全管理的审批系统，提供数据保护和权限管理功能。系统的 /trwfe/service/../ws/identity/user/sysadmin 接口存在信息泄露漏洞，未经身份验证的攻击者可通过该接口获取系统敏感信息，可能导致企业数据泄露和安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5908.html
- https://github.com/kk12-30/2025hvv
- https://www.tutusec.com/topics/2025%E7%89%B9%E6%AE%8A%E6%B4%BB%E5%8A%A8%E6%83%85%E6%8A%A5/page/2?orderby=like
- https://cn-sec.com/archives/4313159.html
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
- https://zone.ci/aliyun/ali_nonvd/371272.html
- https://www.tutusec.com/category/%E6%BC%8F%E6%B4%9E%E6%83%85%E6%8A%A5?orderby=like

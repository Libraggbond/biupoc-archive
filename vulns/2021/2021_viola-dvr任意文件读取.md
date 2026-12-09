---
title: Viola DVR任意文件读取
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: DVR
published: '2021-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5kst48RH8ZNRlW4x3Gkbvr1M_0oFtkaG4L_kb8ddWWhQB8TppK2dGRJs9q9zu8k2EGvm3w
references:
- https://www.ddpoc.com/DVB-2021-3177.html
---

# Viola DVR任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5kst48RH8ZNRlW4x3Gkbvr1M_0oFtkaG4L_kb8ddWWhQB8TppK2dGRJs9q9zu8k2EGvm3w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：DVR
- **收录日期**：2021-12-27
- **PoC 状态**：Not yet public

## 描述

ViolaDVR存在任意文件读取,在登录时，POST请求中有很多字段供使用，其中FILEFAIL参数用于跳转页面显示登陆失败时的信息。由于程序没有对用户的输入做足够的过滤，在用户登陆失败时，攻击者通过修改FILEFAIL标签的值即可重定向到任意文件，实现任意文件读取。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3177.html

---
title: FreeSWITCH默认密码导致远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: FreeSWITCH
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/232JXqILIG5p_JbVCigG9nPbhfKM5qfRczb3pQz9C6vpPvYCXx56df7lxbmAY6tGK_v0ZICfQE-ZKabpFvMGqPlHGl91oLMGOBH532wPMg
references:
- https://www.ddpoc.com/DVB-2021-2232.html
---

# FreeSWITCH默认密码导致远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/232JXqILIG5p_JbVCigG9nPbhfKM5qfRczb3pQz9C6vpPvYCXx56df7lxbmAY6tGK_v0ZICfQE-ZKabpFvMGqPlHGl91oLMGOBH532wPMg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：FreeSWITCH
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

FreeSWITCH 是一个电话的软交换解决方案，包括一个软电话和软交换机用以提供语音和聊天的产品驱动。FreeSWITCH可以用作交换机引擎、PBX、多媒体网关以及多媒体服务器等。攻击者通过FreeSWITCH默认密码可以登录系统管理端，执行系统命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2232.html

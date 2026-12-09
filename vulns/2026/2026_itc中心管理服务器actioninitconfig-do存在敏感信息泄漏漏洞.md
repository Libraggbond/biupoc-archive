---
title: itc中心管理服务器actionInitConfig.do存在敏感信息泄漏漏洞
cve: ''
severity: 高危
type: 信息泄漏
vendor: ''
product: itc中心管理服务器
published: '2026-06-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NI2rNJ7dH1ZMElswSJpUzR_fsytP4BcdxVNzuOW2xbrN69NgKi-dPEzlf1aXX1qvyNdyUx-83nwdVBJbDjjMKuMWlaPqpTzy1EQerTSLfPJNBX_pF2MZaDRKFfzLkT-N6qJ-rw
references:
- https://avd.aliyun.com/detail?id=AVD-2025-1773406
- https://www.gm7.org/archives/88348
- https://www.ddpoc.com/DVB-2026-10957.html
- https://www.hacktwohub.com/4955.html
- https://cn-sec.com/archives/4633028.html
---

# itc中心管理服务器actionInitConfig.do存在敏感信息泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NI2rNJ7dH1ZMElswSJpUzR_fsytP4BcdxVNzuOW2xbrN69NgKi-dPEzlf1aXX1qvyNdyUx-83nwdVBJbDjjMKuMWlaPqpTzy1EQerTSLfPJNBX_pF2MZaDRKFfzLkT-N6qJ-rw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：itc中心管理服务器
- **收录日期**：2026-06-03
- **PoC 状态**：Not yet public

## 描述

itc中心管理服务器actionInitConfig.do接口返回系统初始信息，敏感信息含用户、邮箱账号密码，可获取该敏感信息登录后台系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-1773406
- https://www.gm7.org/archives/88348
- https://www.ddpoc.com/DVB-2026-10957.html
- https://www.hacktwohub.com/4955.html
- https://cn-sec.com/archives/4633028.html

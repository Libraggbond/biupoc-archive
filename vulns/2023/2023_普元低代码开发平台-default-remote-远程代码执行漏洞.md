---
title: 普元低代码开发平台 default remote 远程代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,信创
vendor: ''
product: 普元低代码开发平台default remote
published: '2023-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qSwH05pV3orqGWzXvHu6sdSdJwAogOx5eJrUGmCZ7J51LJI-dlN-iGwUiHPmY8PAoHAW8ErBs2JLaDJUx9AnGirDBCP7lD3M-XbFDW0nIzf4m_N1PYpAwG2-uw
references:
- https://gobysec.net/updates#primeton
---

# 普元低代码开发平台 default remote 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qSwH05pV3orqGWzXvHu6sdSdJwAogOx5eJrUGmCZ7J51LJI-dlN-iGwUiHPmY8PAoHAW8ErBs2JLaDJUx9AnGirDBCP7lD3M-XbFDW0nIzf4m_N1PYpAwG2-uw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,信创
- **影响产品**：普元低代码开发平台default remote
- **收录日期**：2023-08-09
- **PoC 状态**：Not yet public

## 描述

普元低代码开发平台EOS Platform是企业级“一体化数字应用支撑平台”，为企业提供分布式架构下的“应用孵化”与“运维管理”的支撑环境。普元低代码开发平台EOS具备复杂代码开发、敏捷拖拽开发、流程协同开发、服务集成开发、数据分析开发等多种功能开发能力，支持微服务应用的开发、部署、监控、运维、治理等应用生命周期管理工作。defualt 模块 remote 拦截器存在远程代码执行漏洞，攻击者可通过该方式执行任意代码从而控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#primeton

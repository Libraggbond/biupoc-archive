---
title: SISCO MMSLite MMS协议OSI层拒绝服务漏洞
cve: ''
severity: 高危
type: 拒绝服务
vendor: ''
product: ''
published: '2026-09-23 15:10:45'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TeZ9o32kw_nxVwkZi4PoHt7FhTHIp-RCK2cSRHqncyl8C965_WSH2DJBEMTZeRUvJ6uHy8rlG7LYlNLd2eEq25qg_qyilZo
references:
- https://stack.chaitin.com/vuldb/detail/fa9eeee2-8f97-4176-8e18-44eb312427d6
---

# SISCO MMSLite MMS协议OSI层拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TeZ9o32kw_nxVwkZi4PoHt7FhTHIp-RCK2cSRHqncyl8C965_WSH2DJBEMTZeRUvJ6uHy8rlG7LYlNLd2eEq25qg_qyilZo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：拒绝服务
- **收录日期**：2026-09-23 15:10:45
- **PoC 状态**：Not yet public

## 描述

MMSLite 是美国 SISCO 公司基于变电站通信 IEC 61850 标准开发的通讯组件库，用于远程终端单元 RTU、保护装置、可编程逻辑控制器 PLC 等智能电子设备的 MMS 协议解析与交互。SISCO MMSLite 的 MMS 协议 OSI 层存在拒绝服务漏洞。攻击者向采用该套件开发的设备发送恶意构造的协议数据后，可造成设备通信异常或服务中断，影响站内监控采集和控制指令下发。相关设备的 MMS 服务应限制在可信工控或站内网络中使用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/fa9eeee2-8f97-4176-8e18-44eb312427d6

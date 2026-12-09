---
title: 山石网科 HSM-monitor /ft//stoneos/monitor 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 山石网科HSM Monitor
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tAhiaVT53GZZjnobqmj8Bbm7lw33Tb_Xjl5oJFbp607yXv55p8gg8yjETkfnhZD-AtZEAdTCUntMAS9QFDV8MpDi_V_hZ8jYbcj82pT_dkh-z9u25Q
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B1%B1%E7%9F%B3%E7%BD%91%E7%A7%91/%E5%B1%B1%E7%9F%B3%E7%BD%91%E7%A7%91HSM-monitor%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.ddpoc.com/DVB-2025-9823.html
---

# 山石网科 HSM-monitor /ft//stoneos/monitor 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tAhiaVT53GZZjnobqmj8Bbm7lw33Tb_Xjl5oJFbp607yXv55p8gg8yjETkfnhZD-AtZEAdTCUntMAS9QFDV8MpDi_V_hZ8jYbcj82pT_dkh-z9u25Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：山石网科HSM Monitor
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

山石网科安全管理平台HSM（Hillstone Security Management），是基于意图的场景化解决方案综合安全运维管理平台，围绕山石网科安全产品，为企业用户提供安全设备运维、安全SD-WAN组网、WAF设备管理、等保设备管理、 ADC应用交付系统运维、零信任网关管理、安全策略分析、特征库服务器等多种安全场景方案的综合运维管理能力。该系统 9093端口&nbsp;&nbsp;/ft//stoneos/monitor&nbsp;&nbsp;接口存在文件上传漏洞，由于系统未能对用户上传的文件类型和路径进行严格的校验，攻击者可以利用该缺陷，构造恶意的上传请求，将任意文件（如Webshell脚本）上传至服务器的指定目录（WebDaemon/errors）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B1%B1%E7%9F%B3%E7%BD%91%E7%A7%91/%E5%B1%B1%E7%9F%B3%E7%BD%91%E7%A7%91HSM-monitor%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.ddpoc.com/DVB-2025-9823.html

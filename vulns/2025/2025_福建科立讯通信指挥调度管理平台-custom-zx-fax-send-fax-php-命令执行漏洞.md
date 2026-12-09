---
title: 福建科立讯通信指挥调度管理平台 /custom/zx/fax/send_fax.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 福建科立讯通信指挥调度管理平台
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RLQkYmqdNK7-JaqsI6l5KpbksqryusziIwiMm3HjL8UlSUkx8iggrcHSsvdE4WOlWzSm7bA5FrO1F861kZGvBVDLnbyZkqSoa4Q0mpI1LKuQk0es21Xb4Qi2eCQBLL-ZMgkxj8vgzYhMf-thHJW4TlfYQxit-10
references:
- https://cn-sec.com/archives/4013012.html
- https://blog.csdn.net/m0_74402888/article/details/142290167
- https://mrxn.net/jswz/custom-zx-upload-rce.html
- https://cloud.tencent.com/developer/article/2440967
- https://cn-sec.com/archives/2413742.html
---

# 福建科立讯通信指挥调度管理平台 /custom/zx/fax/send_fax.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RLQkYmqdNK7-JaqsI6l5KpbksqryusziIwiMm3HjL8UlSUkx8iggrcHSsvdE4WOlWzSm7bA5FrO1F861kZGvBVDLnbyZkqSoa4Q0mpI1LKuQk0es21Xb4Qi2eCQBLL-ZMgkxj8vgzYhMf-thHJW4TlfYQxit-10) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：福建科立讯通信指挥调度管理平台
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

福建科立讯通信指挥调度管理平台是一个专门针对通信行业的管理平台。该产品旨在提供高效的指挥调度和管理解决方案，以帮助通信运营商或相关机构实现更好的运营效率和服务质量。该平台提供强大的指挥调度功能，可以实时监控和管理通信网络设备、维护人员和工作任务等。用户可以通过该平台发送指令、调度人员、分配任务，并即时获取现场反馈和报告。福建科立讯通信有限公司指挥调度管理平台/custom/zx/fax/send_fax.php接口存在命令执行漏洞，攻击者可利用该漏洞执行任意系统命令，导致系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4013012.html
- https://blog.csdn.net/m0_74402888/article/details/142290167
- https://mrxn.net/jswz/custom-zx-upload-rce.html
- https://cloud.tencent.com/developer/article/2440967
- https://cn-sec.com/archives/2413742.html

---
title: RPi摄像头控制软件preview.php页面download1参数-任意文件读取
cve: ''
severity: 低危
type: 任意文件读取
vendor: ''
product: RPi摄像头控制软件
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/roNbbKFLrUPtIrHIqObQe32dz4Vg5xicGVFpHWhAMgZd7ISuf3Hvtmi1VojHgM_INTSgBHRqChQlN9SvjCpVBPPQkbpIf-VA6G5Pk6nJFwncSvMa4t6KEUbHJ_h-YNR7C5Ej-UeA
references:
- https://www.ddpoc.com/DVB-2021-514.html
---

# RPi摄像头控制软件preview.php页面download1参数-任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/roNbbKFLrUPtIrHIqObQe32dz4Vg5xicGVFpHWhAMgZd7ISuf3Hvtmi1VojHgM_INTSgBHRqChQlN9SvjCpVBPPQkbpIf-VA6G5Pk6nJFwncSvMa4t6KEUbHJ_h-YNR7C5Ej-UeA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件读取
- **影响产品**：RPi摄像头控制软件
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】RPi摄像头控制软件 【涉及版本】<6.4 【漏洞描述】RPi摄像头在全世界广泛用于各种视频录制和监控场合。其版本6.4以下的摄像头控制平台存在任意文件读取文件，尤其输入的参数没有任何对恶意字符的过滤，导致攻击者可以任意跳转目录，读取敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-514.html

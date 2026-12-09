---
title: NUUO Crystal Server /upload.php 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: ''
published: '2026-11-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LBzENd8juVFhCsM3K-yhpqkBYT94_T5bhoibuRkfFqUIGKPv-dQz-HRElINcQQHR5XPxFHn0-LEP021U3agDOfbtkEOKia_RBTnAbqo
references:
- https://gobysec.net/updates#
---

# NUUO Crystal Server /upload.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LBzENd8juVFhCsM3K-yhpqkBYT94_T5bhoibuRkfFqUIGKPv-dQz-HRElINcQQHR5XPxFHn0-LEP021U3agDOfbtkEOKia_RBTnAbqo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **收录日期**：2026-11-20
- **PoC 状态**：Not yet public

## 描述

NUUO Crystal Server 是 NUUO 公司推出的视频监控管理平台，用于集中管理摄像机、录像与告警数据，广泛应用于园区、楼宇与商业场所的视频监控网络。该产品 /upload.php 接口存在文件上传漏洞，未认证攻击者可向 Web 可访问目录写入可执行脚本，并通过访问上传文件在服务器上执行任意代码，进而完全控制视频监控设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#

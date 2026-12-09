---
title: WVP-GB28181-Pro /api/server/info 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: WVP-GB28181-Pro
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e4uEAV4nKB8hVM0utNnq6KXXYGKR-1KWR44gSsMrusM-f6c-jAt7VLlj50dfrsCA_BPMddA2hgRf7D5mdAb-aMa4okhy8XATvzKdPxe-SgWT
references:
- https://cn-sec.com/archives/2854877.html
- https://zone.ci/secarticles/wx/489092.html
- https://github.com/648540858/wvp-GB28181-pro/issues/933
- https://cn-sec.com/archives/4941093.html
- http://zone.ci/secarticles/wx/478408.html
- https://github.com/648540858/wvp-GB28181-pro
- https://socradar.io/labs/app/cve-radar/CVE-2024-36523
- https://nvd.nist.gov/nvd.cfm?cvename=CVE-2024-37665
---

# WVP-GB28181-Pro /api/server/info 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e4uEAV4nKB8hVM0utNnq6KXXYGKR-1KWR44gSsMrusM-f6c-jAt7VLlj50dfrsCA_BPMddA2hgRf7D5mdAb-aMa4okhy8XATvzKdPxe-SgWT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：WVP-GB28181-Pro
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

WVP-GB28181-Pro是基于GB28181协议的国产视频监控联网管理平台，主要用于安防监控领域的摄像头设备接入和管理。该产品提供国标设备接入、视频流代理、云台控制、录像管理等核心功能，广泛应用于智慧城市、交通监控、园区安防等重点行业场景。WVP-GB28181-Pro在JWT实现中使用硬编码的RSA私钥，攻击者可利用该私钥伪造管理员Token，绕过认证机制获取系统最高权限，访问敏感接口获取服务器信息和配置。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2854877.html
- https://zone.ci/secarticles/wx/489092.html
- https://github.com/648540858/wvp-GB28181-pro/issues/933
- https://cn-sec.com/archives/4941093.html
- http://zone.ci/secarticles/wx/478408.html
- https://github.com/648540858/wvp-GB28181-pro
- https://socradar.io/labs/app/cve-radar/CVE-2024-36523
- https://nvd.nist.gov/nvd.cfm?cvename=CVE-2024-37665

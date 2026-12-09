---
title: NUUO Network Video Recorder 命令注入漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: nuuonetworkvideorecorder
published: '2019-06-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sTEW6LjiN3ESQmuaizQHvlNdZwGM391b5JUKLLR91a8oSAaZbjcAOE0EDKo06Qyeb0vVBix3WKq8tXHD2rmQbnER2nZPcCw-OA
references:
- https://www.sentinelone.com/vulnerability-database/cve-2025-1338/
- https://stack.chaitin.com/vuldb/detail/0f6e3a88-0823-4061-bd32-1c3c96b63b3d
- https://www.cnblogs.com/0neOr2eR0/p/18726215
- https://www.twcert.org.tw/newepaper/cp-67-2825-5b9b9-3.html
- https://www.kb.cert.org/vuls/id/856152
- https://nvd.nist.gov/vuln/detail/cve-2019-9653
- https://www.tenable.com/blog/tenable-research-advisory-peekaboo-critical-vulnerability-in-nuuo-network-video-recorder
- https://nsfocusglobal.com/vulnerabilities-discovered-in-nuuo-network-video-recorder/
- https://www.cctvcalculator.net/en/knowledges/vulnerability-database/
- https://feedly.com/cve/CVE-2019-9653
---

# NUUO Network Video Recorder 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sTEW6LjiN3ESQmuaizQHvlNdZwGM391b5JUKLLR91a8oSAaZbjcAOE0EDKo06Qyeb0vVBix3WKq8tXHD2rmQbnER2nZPcCw-OA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：nuuonetworkvideorecorder
- **收录日期**：2019-06-01
- **PoC 状态**：Not yet public

## 描述

NUUO Network Video Recorder（NVR）是中国台湾NUUO公司的一款网络视频记录器。 使用1.7.x版本至3.3.x版本固件的NUUO NVR中存在安全漏洞。攻击者可通过向handle_load_config.php文件发送shell元字符利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2025-1338/
- https://stack.chaitin.com/vuldb/detail/0f6e3a88-0823-4061-bd32-1c3c96b63b3d
- https://www.cnblogs.com/0neOr2eR0/p/18726215
- https://www.twcert.org.tw/newepaper/cp-67-2825-5b9b9-3.html
- https://www.kb.cert.org/vuls/id/856152
- https://nvd.nist.gov/vuln/detail/cve-2019-9653
- https://www.tenable.com/blog/tenable-research-advisory-peekaboo-critical-vulnerability-in-nuuo-network-video-recorder
- https://nsfocusglobal.com/vulnerabilities-discovered-in-nuuo-network-video-recorder/
- https://www.cctvcalculator.net/en/knowledges/vulnerability-database/
- https://feedly.com/cve/CVE-2019-9653

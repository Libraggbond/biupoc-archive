---
title: 杭州九麒科技-BigAnt即时通讯系统 /index.php/Api/DispersedAddin/upload_file 文件上传漏洞（CNNVD-2025-42704091）
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 杭州九麒科技BigAnt即时通讯系统
published: '2026-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pMoFfp-A-f3ccyC0w8k7bwEKXC55fOIJZTDc9zEXqc_r3RnY7I474V7Ecv0n5WbqFMjEX5CGP5FaqbFQEv_aocBd3rGKkB3lcid3ttNNTTYy2rlN55Ea9n6GW89utq9PVBEXBdNeNAVuEE7AEi3Bp1EyCdcS4C7UXiI-temVnMHcZBS4Jtor9K_V1JX7m9Vn76-hEoDkNDB46hYI
references:
- https://www.gm7.org/archives/39877
- https://www.gm7.org/archives/39011
- https://cn-sec.com/archives/4983996.html
- https://cn-sec.com/archives/tag/cnnvd-2025-42704091
- https://x.threatbook.com/v5/vul/XVE-2025-33159
- https://www.cnnvd.org.cn/
---

# 杭州九麒科技-BigAnt即时通讯系统 /index.php/Api/DispersedAddin/upload_file 文件上传漏洞（CNNVD-2025-42704091）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pMoFfp-A-f3ccyC0w8k7bwEKXC55fOIJZTDc9zEXqc_r3RnY7I474V7Ecv0n5WbqFMjEX5CGP5FaqbFQEv_aocBd3rGKkB3lcid3ttNNTTYy2rlN55Ea9n6GW89utq9PVBEXBdNeNAVuEE7AEi3Bp1EyCdcS4C7UXiI-temVnMHcZBS4Jtor9K_V1JX7m9Vn76-hEoDkNDB46hYI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：杭州九麒科技BigAnt即时通讯系统
- **收录日期**：2026-02-06
- **PoC 状态**：Not yet public

## 描述

杭州九麒科技大蚂蚁即时通讯系统是为企业提供实时消息传递、文件共享和团队协作的一体化通信平台。漏洞源于系统 API 接口未对上传文件的类型及存储路径进行严格校验，攻击者可通过 file_info 参数允许通过 ../ 符号进行路径穿越，绕过预设的存储目录，将恶意文件直接写入 Web 根目录，从而获取服务器控制权限并窃取用户通信数据。此漏洞无须用户权限，攻击者可通过该漏洞上传 Webshell，进而控制服务器并窃取用户通信数据，建议受影响用户尽快修复。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/39877
- https://www.gm7.org/archives/39011
- https://cn-sec.com/archives/4983996.html
- https://cn-sec.com/archives/tag/cnnvd-2025-42704091
- https://x.threatbook.com/v5/vul/XVE-2025-33159
- https://www.cnnvd.org.cn/

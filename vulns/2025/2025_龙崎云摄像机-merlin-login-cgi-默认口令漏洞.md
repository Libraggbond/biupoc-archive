---
title: 龙崎云摄像机 /merlin/Login.cgi 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: 龙崎云摄像机
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mJPy-Kjg4IMMmFIdV1jMDo9gIme_VNUgaBc0cpe8pdt8vwzLwILwKA6HtDxMdiHbsiT-UUgRuVptP8IKTg6U6o4x2Jz1VOEdYC9dBWAV-KIrXw
references:
- https://github.com/ihebski/DefaultCreds-cheat-sheet/blob/main/DefaultCreds-Cheat-Sheet.csv
- https://mauritsvanaltvorst.com/rce-insecure-ip-camera
- https://www.cisa.gov/news-events/bulletins/sb25-349
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E6%B7%B1%E4%BF%A1%E6%9C%8D-NGAF%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99-login.cgi-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.clouddefense.ai/cve/2023/CVE-2023-30351
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%B7%B1%E4%BF%A1%E6%9C%8D-%E5%BA%94%E7%94%A8%E4%BA%A4%E4%BB%98%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-login-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# 龙崎云摄像机 /merlin/Login.cgi 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mJPy-Kjg4IMMmFIdV1jMDo9gIme_VNUgaBc0cpe8pdt8vwzLwILwKA6HtDxMdiHbsiT-UUgRuVptP8IKTg6U6o4x2Jz1VOEdYC9dBWAV-KIrXw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：龙崎云摄像机
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

龙崎云摄像机是一款用于视频监控的智能设备，通常应用于家庭、办公室、商铺等场所的安全监控。该摄像机支持高清晰度的视频流传输，并可以通过网络进行远程监控。用户可以通过专用的客户端或Web界面查看实时监控视频、回放历史录像、进行设备设置和配置。&nbsp;&nbsp;龙崎云摄像机存在默认⼝令，攻击者可利⽤默认⼝令&nbsp;admin/123456&nbsp;登录系统后台，查看监控预览、回放、相关参数配置

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ihebski/DefaultCreds-cheat-sheet/blob/main/DefaultCreds-Cheat-Sheet.csv
- https://mauritsvanaltvorst.com/rce-insecure-ip-camera
- https://www.cisa.gov/news-events/bulletins/sb25-349
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E6%B7%B1%E4%BF%A1%E6%9C%8D-NGAF%E4%B8%8B%E4%B8%80%E4%BB%A3%E9%98%B2%E7%81%AB%E5%A2%99-login.cgi-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.clouddefense.ai/cve/2023/CVE-2023-30351
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%B7%B1%E4%BF%A1%E6%9C%8D-%E5%BA%94%E7%94%A8%E4%BA%A4%E4%BB%98%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F-login-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md

---
title: HIKVISION iVMS /eps/triggerSnapshot/download.action 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 海康威视
product: HIKVISION iVMS
published: '2025-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-rkL29gOylh5ug-2Jrr1Mh_75eyL6AxSpMC2OPiB_wYk2FdZIHJaDTkZDgrypruNnwJegjnRmobH3cx4Vv1ry1eqtQktdA4vicYwyG66ka1Ny4ct92S6SEzWKKfP_eLxmg
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-download-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/user_hs/article/details/146178867
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HIKVISION%20iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20download%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/1756294.html
- https://download.xray.cool/vul/453vul.pdf
---

# HIKVISION iVMS /eps/triggerSnapshot/download.action 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-rkL29gOylh5ug-2Jrr1Mh_75eyL6AxSpMC2OPiB_wYk2FdZIHJaDTkZDgrypruNnwJegjnRmobH3cx4Vv1ry1eqtQktdA4vicYwyG66ka1Ny4ct92S6SEzWKKfP_eLxmg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：HIKVISION iVMS
- **收录日期**：2025-03-14
- **PoC 状态**：Not yet public

## 描述

海康威视iVMS（智能视频管理系统）是一款集视频监控、存储、管理、分析于一体的综合管理平台，广泛应用于安防领域。该产品支持多设备接入，提供实时监控、录像回放、智能分析、报警管理等功能，具备高可靠性和易用性，适用于各类场景如智慧城市、交通、金融、教育等，帮助用户实现高效、智能的安全管理。海康威视iVMS download.action存在任意文件读取漏洞，攻击者可以读取服务器任何文件，获取服务器敏感信息&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/HIKVISION-iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-download-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/user_hs/article/details/146178867
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HIKVISION%20iVMS-8700%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20download%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/1756294.html
- https://download.xray.cool/vul/453vul.pdf

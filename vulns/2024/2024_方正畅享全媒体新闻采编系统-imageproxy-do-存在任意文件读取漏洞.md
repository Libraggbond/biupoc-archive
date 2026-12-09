---
title: 方正畅享全媒体新闻采编系统 imageProxy.do 存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: 方正
product: 方正畅享全媒体新闻采编系统
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7hkpJTCpG1yayqO2itdrlq1QGLeRyBVmm4LkVz-fiOIf1Xh_EMk894PdIfQbgXvhOQOpPab-rImsC5JQbDBkjM3IC7Rs8wRi91alSgljXXvibLoMusYowmrZ22vaP76AKco2FcBzv8IsaKWlVL9b
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FimageProxy.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3585143.html
- https://cn-sec.com/archives/3836006.html
- https://github.com/laoa1573/wy876/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FimageProxy.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148267538
- https://wiki.shikangsi.com/post/5365/
- https://cn-sec.com/archives/tag/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9F
---

# 方正畅享全媒体新闻采编系统 imageProxy.do 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7hkpJTCpG1yayqO2itdrlq1QGLeRyBVmm4LkVz-fiOIf1Xh_EMk894PdIfQbgXvhOQOpPab-rImsC5JQbDBkjM3IC7Rs8wRi91alSgljXXvibLoMusYowmrZ22vaP76AKco2FcBzv8IsaKWlVL9b) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：方正畅享全媒体新闻采编系统
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

方正全媒体新闻采编系统是一个面向媒体深度融合的技术平台。它基于大数据和AI技术，集成了指挥中心、采集中心、编辑中心、发布中心、绩效考核中心、资料中心等多个功能。方正畅享全媒体新闻采编系统imageProxy.do存在任意文件读取漏洞，未经身份认证的攻击者可以利用此漏洞读取系统内部配置文件，获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FimageProxy.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3585143.html
- https://cn-sec.com/archives/3836006.html
- https://github.com/laoa1573/wy876/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FimageProxy.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/jd_cx/article/details/148267538
- https://wiki.shikangsi.com/post/5365/
- https://cn-sec.com/archives/tag/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9F

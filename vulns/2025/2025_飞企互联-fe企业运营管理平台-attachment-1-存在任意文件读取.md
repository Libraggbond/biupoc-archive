---
title: 飞企互联-FE企业运营管理平台 attachment/1 存在任意文件读取
cve: ''
severity: 高危
type: 任意文件读取
vendor: 飞企互联
product: 飞企互联FE企业运营管理平台
published: '2025-09-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l2OgK3EBG0Zj1W5dDUeLg-i4nKpC4XtinQj7jUi3_Xtld72ISn2ejVTDNyA7z2Kw8VHW8l0BdhFfrzwJrm8RzVIsdgjATx3V2unzoJT608B5mGIAaEh1_1-GlW4Wiag3YCWCvU43gK0
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0ProxyServletUti%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://developer.cloud.tencent.com/article/2395082
- https://www.ctfiot.com/134146.html
- https://github.com/jinghu11/Kpanda-vulnerability/blob/main/F1-10%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.pdf
- https://cn-sec.com/archives/2666161.html
- https://peiqi.wgpsec.org/wiki/webapp/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94%20FE%E4%B8%9A%E5%8A%A1%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%20ShowImageServlet%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2024-7342.html
- https://blog.csdn.net/wan___she__pi/article/details/137101523
---

# 飞企互联-FE企业运营管理平台 attachment/1 存在任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l2OgK3EBG0Zj1W5dDUeLg-i4nKpC4XtinQj7jUi3_Xtld72ISn2ejVTDNyA7z2Kw8VHW8l0BdhFfrzwJrm8RzVIsdgjATx3V2unzoJT608B5mGIAaEh1_1-GlW4Wiag3YCWCvU43gK0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：飞企互联FE企业运营管理平台
- **收录日期**：2025-09-04
- **PoC 状态**：Not yet public

## 描述

飞企互联-FE企业运营管理平台/servlet/webchat/attachment/1存在任意文传读取，攻击者可利用此漏洞读取任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0ProxyServletUti%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://developer.cloud.tencent.com/article/2395082
- https://www.ctfiot.com/134146.html
- https://github.com/jinghu11/Kpanda-vulnerability/blob/main/F1-10%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94-FE%E4%BC%81%E4%B8%9A%E8%BF%90%E8%90%A5%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.pdf
- https://cn-sec.com/archives/2666161.html
- https://peiqi.wgpsec.org/wiki/webapp/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94/%E9%A3%9E%E4%BC%81%E4%BA%92%E8%81%94%20FE%E4%B8%9A%E5%8A%A1%E5%8D%8F%E4%BD%9C%E5%B9%B3%E5%8F%B0%20ShowImageServlet%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.ddpoc.com/DVB-2024-7342.html
- https://blog.csdn.net/wan___she__pi/article/details/137101523

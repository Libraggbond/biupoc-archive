---
title: 关于NC系统saveImageServlet接口和saveXmlToFIleServlet接口的任意文件上传漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC系统
published: '2024-11-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/K5BrN70ZsVP4LGfphibOv0VSw9LuEdkv38nLXGZxRW--qUAeZcsh_NCyul6FJY2bQAWimX-W2s4P8SxmNXQRFbtvmGSeD27p8o9M5G9tnU_mVxbGwGwORpd-M1cIbkff9YYBGJlsVxE2JFGQXDFGnHfcYRem9krbWQ
references:
- https://www.ddpoc.com/DVB-2024-6620.html
- https://cn-sec.com/archives/2641002.html
- https://blog.csdn.net/wan___she__pi/article/details/137953339
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BNC_saveImageServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3278359.html
- https://ti.qianxin.com/vulnerability/notice-detail/25
---

# 关于NC系统saveImageServlet接口和saveXmlToFIleServlet接口的任意文件上传漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K5BrN70ZsVP4LGfphibOv0VSw9LuEdkv38nLXGZxRW--qUAeZcsh_NCyul6FJY2bQAWimX-W2s4P8SxmNXQRFbtvmGSeD27p8o9M5G9tnU_mVxbGwGwORpd-M1cIbkff9YYBGJlsVxE2JFGQXDFGnHfcYRem9krbWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC系统
- **收录日期**：2024-11-05
- **PoC 状态**：Not yet public

## 描述

NC系统的saveXmlToFIleServlet接口、saveImageServlet接口中的filename参数缺乏校验导致任意文件上传，可能造成服务器被后门控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6620.html
- https://cn-sec.com/archives/2641002.html
- https://blog.csdn.net/wan___she__pi/article/details/137953339
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BNC_saveImageServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3278359.html
- https://ti.qianxin.com/vulnerability/notice-detail/25

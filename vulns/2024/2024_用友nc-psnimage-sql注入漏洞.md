---
title: 用友NC psnImage SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 用友
product: 用友NC
published: '2024-08-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/asnBbyrH0JZmSXIkrIPvSIfNI6NXR3Y7XL658mX9CXF0tcdbEXlSuADOv-ajMm2eo_bmoJULV7Pwyw
references:
- https://starmap.dbappsecurity.com.cn/info/6973
- https://cn-sec.com/archives/3382437.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
- https://www.sxxdckj.com/cms/a/yong-you-wang-luo-ke-ji-gu-fen-you-xian-gong-si-yong-you-NC-cun-zai-SQL-zhu-ru-lou-dong-CNVD-2024-31573.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3download%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.sohu.com/a/902330631_121124365
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 用友NC psnImage SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/asnBbyrH0JZmSXIkrIPvSIfNI6NXR3Y7XL658mX9CXF0tcdbEXlSuADOv-ajMm2eo_bmoJULV7Pwyw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：用友NC
- **收录日期**：2024-08-17
- **PoC 状态**：Not yet public

## 描述

用友NC存在SQL注入漏洞。此漏洞是由于psnImage对于用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://starmap.dbappsecurity.com.cn/info/6973
- https://cn-sec.com/archives/3382437.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
- https://www.sxxdckj.com/cms/a/yong-you-wang-luo-ke-ji-gu-fen-you-xian-gong-si-yong-you-NC-cun-zai-SQL-zhu-ru-lou-dong-CNVD-2024-31573.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3download%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.sohu.com/a/902330631_121124365
- https://zhuanlan.zhihu.com/p/1932214870562047555

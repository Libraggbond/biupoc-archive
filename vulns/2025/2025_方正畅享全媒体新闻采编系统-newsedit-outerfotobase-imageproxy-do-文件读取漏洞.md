---
title: 方正畅享全媒体新闻采编系统 /newsedit/outerfotobase/imageProxy.do 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 方正
product: 方正畅享全媒体新闻采编系统
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8KexFBYiNVWuiMELHrWWab3e_nFJhbnNTYhG2Dxv4D6FsEMKAFgzkZt9JshlVMweDb7zXEa2uJG0VKdQ0RA8Yy3yV6vq6uOfWjvPUR2QcJwyqsmdAd5rd-kuQrFc2FtLfPIpCBgazpZDf0DAP0J81V9NqwlQf0Og73f3
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FimageProxy.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3585143.html
- https://cn-sec.com/archives/3836006.html
- https://github.com/laoa1573/wy876/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FimageProxy.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1875133730320596993
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 方正畅享全媒体新闻采编系统 /newsedit/outerfotobase/imageProxy.do 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8KexFBYiNVWuiMELHrWWab3e_nFJhbnNTYhG2Dxv4D6FsEMKAFgzkZt9JshlVMweDb7zXEa2uJG0VKdQ0RA8Yy3yV6vq6uOfWjvPUR2QcJwyqsmdAd5rd-kuQrFc2FtLfPIpCBgazpZDf0DAP0J81V9NqwlQf0Og73f3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：方正畅享全媒体新闻采编系统
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

方正畅享全媒体新闻采编系统是一款以内容资产为核心的智能化融合媒体业务平台，涵盖新闻生产的多个环节，包括策、采、编、发、存、传、评、营等。该系统的 imageProxy.do 接口存在任意文件读取漏洞，未经身份验证的攻击者可以通过该漏洞读取系统关键文件（如数据库配置文件、系统配置文件等），可能导致敏感信息泄露，进一步威胁系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FimageProxy.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3585143.html
- https://cn-sec.com/archives/3836006.html
- https://github.com/laoa1573/wy876/blob/main/wpoc/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E7%95%85%E4%BA%AB%E5%85%A8%E5%AA%92%E4%BD%93%E6%96%B0%E9%97%BB%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9FimageProxy.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1875133730320596993
- https://zhuanlan.zhihu.com/p/1932214870562047555

---
title: 致远互联 AnalyticsCloud 任意文件读取漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: 致远
product: 致远互联AnalyticsCloud
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fkDqldbVuTDYFXbztMbtCmrcrI708V8iFFCkaDKTwLRB71AxA3Oixg9a1-8TRgzCDFEQpf4Di2jY6l0iVli8uRQi3fI0kBHwqgPAq96VPA
references:
- https://cn-sec.com/archives/2986856.html
- https://cn-sec.com/archives/3917129.html
- https://cn-sec.com/archives/4785060.html
- https://sxksec.cn/2025/04/17/lou-dong-zhi-shi-ku/zhi-yuan-analyticscloud-fen-xi-yun-ren-yi-wen-jian-du-qu-lou-dong/
- https://zone.ci/secarticles/wx/476236.html
- https://github.com/x-xx-xxx-xxxx/wy876-POC/blob/main/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94AnalyticsCloud%E5%88%86%E6%9E%90%E4%BA%91%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/admin772/POC/blob/main/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94AnalyticsCloud%E5%88%86%E6%9E%90%E4%BA%91%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 致远互联 AnalyticsCloud 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fkDqldbVuTDYFXbztMbtCmrcrI708V8iFFCkaDKTwLRB71AxA3Oixg9a1-8TRgzCDFEQpf4Di2jY6l0iVli8uRQi3fI0kBHwqgPAq96VPA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：致远互联AnalyticsCloud
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

致远互联 AnalyticsCloud 存在任意文件读取漏洞。此漏洞是由于对用户访问的URI缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2986856.html
- https://cn-sec.com/archives/3917129.html
- https://cn-sec.com/archives/4785060.html
- https://sxksec.cn/2025/04/17/lou-dong-zhi-shi-ku/zhi-yuan-analyticscloud-fen-xi-yun-ren-yi-wen-jian-du-qu-lou-dong/
- https://zone.ci/secarticles/wx/476236.html
- https://github.com/x-xx-xxx-xxxx/wy876-POC/blob/main/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94AnalyticsCloud%E5%88%86%E6%9E%90%E4%BA%91%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/admin772/POC/blob/main/%E8%87%B4%E8%BF%9COA/%E8%87%B4%E8%BF%9C%E4%BA%92%E8%81%94AnalyticsCloud%E5%88%86%E6%9E%90%E4%BA%91%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md

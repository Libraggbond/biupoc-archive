---
title: 北大方正全媒体 /newsedit/tokenHelp/getUserInfo.do 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: 方正
product: 北大方正全媒体
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ByEoa-ydZb3uAdI3S-ZoG5UODZT3krWB2rxL-wDgoHR3JJv4LXhKf3g4x0P6ZtgqFYCyETuEWwEtYya66__B1fhsI33R158DeK5X6Pk4PCAXXtxUmuGCnv_-AlAZ1dUJAu64IqAp
references:
- https://wiki.shikangsi.com/post/5673/
- https://wiki.shikangsi.com/profile/1408/?page=3
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8syn.do%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-19856
- https://cn-sec.com/archives/3836006.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 北大方正全媒体 /newsedit/tokenHelp/getUserInfo.do 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ByEoa-ydZb3uAdI3S-ZoG5UODZT3krWB2rxL-wDgoHR3JJv4LXhKf3g4x0P6ZtgqFYCyETuEWwEtYya66__B1fhsI33R158DeK5X6Pk4PCAXXtxUmuGCnv_-AlAZ1dUJAu64IqAp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：北大方正全媒体
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

方正全媒体采编系统（FZMediaEditor）是一款专业的新闻采编系统，用于新闻机构、媒体公司等组织进行新闻的采编、编辑和发布管理。其getUserInfo.do&nbsp;接口存在信息泄露漏洞，未授权的攻击者可获取数据库敏感信息 。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.shikangsi.com/post/5673/
- https://wiki.shikangsi.com/profile/1408/?page=3
- https://github.com/Sec-Fork/POC-20241008/blob/main/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93/%E6%96%B9%E6%AD%A3%E5%85%A8%E5%AA%92%E4%BD%93%E9%87%87%E7%BC%96%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8syn.do%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-19856
- https://cn-sec.com/archives/3836006.html
- https://zhuanlan.zhihu.com/p/1932214870562047555

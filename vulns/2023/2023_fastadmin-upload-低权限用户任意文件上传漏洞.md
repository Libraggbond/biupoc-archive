---
title: FastAdmin /upload 低权限用户任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: fastadmin
product: FastAdmin
published: '2023-07-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PffrnTwhBoqDkxWd2hm6BEYfXAPGlPd-gP0x5Iv7jL6IaN05IuOSnOkNLKtbXsHnnucgXHZBf7D1ISSPOMzf-MbSw3pM3MYE7OMG4C2HLw1t0Jka
references:
- https://cloud.tencent.com/developer/article/1818271
- https://zhuanlan.zhihu.com/p/370194820
- http://www.xcxan.cn/archives/288
- https://cloud.tencent.com/developer/article/2304655
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/FastAdmin/FastAdmin%20%E4%BC%9A%E5%91%98%E4%B8%AD%E5%BF%83%E5%89%8D%E5%8F%B0getshell/
- https://cn-sec.com/archives/2113378.html
- https://ask.fastadmin.net/question/27824.html
- https://nosec.org/m/share/4713.html
- https://github.com/advisories/GHSA-rc7g-prg9-344f
- https://cloud.tencent.com/developer/article/2548357
---

# FastAdmin /upload 低权限用户任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PffrnTwhBoqDkxWd2hm6BEYfXAPGlPd-gP0x5Iv7jL6IaN05IuOSnOkNLKtbXsHnnucgXHZBf7D1ISSPOMzf-MbSw3pM3MYE7OMG4C2HLw1t0Jka) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：FastAdmin
- **收录日期**：2023-07-21
- **PoC 状态**：Not yet public

## 描述

FastAdmin存在文件上传漏洞, 低权限用户可利用该漏洞获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/1818271
- https://zhuanlan.zhihu.com/p/370194820
- http://www.xcxan.cn/archives/288
- https://cloud.tencent.com/developer/article/2304655
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/FastAdmin/FastAdmin%20%E4%BC%9A%E5%91%98%E4%B8%AD%E5%BF%83%E5%89%8D%E5%8F%B0getshell/
- https://cn-sec.com/archives/2113378.html
- https://ask.fastadmin.net/question/27824.html
- https://nosec.org/m/share/4713.html
- https://github.com/advisories/GHSA-rc7g-prg9-344f
- https://cloud.tencent.com/developer/article/2548357

---
title: 畅捷通T+ DownLoadBlockFile 存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: 用友
product: 畅捷通T+
published: '2026-03-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F8wCVG1uUAojz58i1esC05MWrwUATJ83LuqUqXXmoGcBLJlxKWgGQia3W3z5-fHW8DCHjLs5vOzebdhYWyO6UqC2EiuQjv-IRch0PXKwffPpjKlAFueh
references:
- https://github.com/kailing0220/-T-
- https://www.cnblogs.com/pursue-security/p/17684714.html
- https://zhuanlan.zhihu.com/p/616030488
- https://cn-sec.com/archives/2578791.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8B%20%E7%95%85%E6%8D%B7%E9%80%9AT%2B%20DownloadProxy.aspx%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145728956
- https://zhuanlan.zhihu.com/p/646157927
- https://peiqi.wgpsec.org/wiki/webapp/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8B%20%E7%95%85%E6%8D%B7%E9%80%9AT+%20DownloadProxy.aspx%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/5143175.html
- https://zone.ci/e/tags/?tagname=%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E
- https://vip.vulbox.com/detail/1777523639692955648
- https://www.ddpoc.com/DVB-2026-10941.html
---

# 畅捷通T+ DownLoadBlockFile 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F8wCVG1uUAojz58i1esC05MWrwUATJ83LuqUqXXmoGcBLJlxKWgGQia3W3z5-fHW8DCHjLs5vOzebdhYWyO6UqC2EiuQjv-IRch0PXKwffPpjKlAFueh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：畅捷通T+
- **收录日期**：2026-03-12
- **PoC 状态**：Not yet public

## 描述

该产品 DownLoadBlockFile 存在任意文件读取漏洞，攻击者可通过该漏洞获取系统内部敏感文件信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kailing0220/-T-
- https://www.cnblogs.com/pursue-security/p/17684714.html
- https://zhuanlan.zhihu.com/p/616030488
- https://cn-sec.com/archives/2578791.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8B%20%E7%95%85%E6%8D%B7%E9%80%9AT%2B%20DownloadProxy.aspx%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145728956
- https://zhuanlan.zhihu.com/p/646157927
- https://peiqi.wgpsec.org/wiki/webapp/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8B%20%E7%95%85%E6%8D%B7%E9%80%9AT+%20DownloadProxy.aspx%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/5143175.html
- https://zone.ci/e/tags/?tagname=%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E
- https://vip.vulbox.com/detail/1777523639692955648
- https://www.ddpoc.com/DVB-2026-10941.html

---
title: 万户OA /download_old.jsp 路径存在任意文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 万户
product: 万户OA
published: '2022-11-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nJ45MWes8f5PgDTF5q50yQB85AjY5fisP70T0vV4qsdjrNaxDUnNELDgpRCWWzA5DN7_rdIguZh4YPpGwQCqfzTSFAU4C1PiHZyXkY0c4bd_F5FA_oTAJ6Xr
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-download_old.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20download_old.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.html
- https://www.hackjie.com/docs/3346.html
- https://qkl.seebug.org/vuldb/ssvid-96189
- https://cn-sec.com/archives/1495070.html
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-077439
- https://www.ddpoc.com/DVB-2021-2629.html
---

# 万户OA /download_old.jsp 路径存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nJ45MWes8f5PgDTF5q50yQB85AjY5fisP70T0vV4qsdjrNaxDUnNELDgpRCWWzA5DN7_rdIguZh4YPpGwQCqfzTSFAU4C1PiHZyXkY0c4bd_F5FA_oTAJ6Xr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：万户OA
- **收录日期**：2022-11-25
- **PoC 状态**：Not yet public

## 描述

万户OA download_old.jsp文件存在任意文件下载漏洞，攻击者通过漏洞可以下载服务器上的任意文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-download_old.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20download_old.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.html
- https://www.hackjie.com/docs/3346.html
- https://qkl.seebug.org/vuldb/ssvid-96189
- https://cn-sec.com/archives/1495070.html
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-077439
- https://www.ddpoc.com/DVB-2021-2629.html

---
title: 万户OA informationmanager_upload.jsp 任意文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: 万户
product: 万户OA
published: '2025-09-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qZveGfqFy0XzqaVO5OytYBoQrzVXpTvpqUt63JM4C5doWfdzkJE2ybdwxPPKqcGUV_Si2NtzfM0V0GD9xiNXzESu7lzIs_4qMaTj4geDzajQOVFV2Yj_WxaD
references:
- https://github.com/zan8in/pocwiki/blob/main/%E4%B8%87%E6%88%B7OA-upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-91449
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-067391
- https://cn-sec.com/archives/17049.html
- https://www.ddpoc.com/DVB-2024-6862.html
- https://stack.chaitin.com/techblog/detail/180
- https://qkl.seebug.org/appdir/ezOFFICE
- https://www.zixuephp.com/html/hkgf/2015_04/28356.html
---

# 万户OA informationmanager_upload.jsp 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qZveGfqFy0XzqaVO5OytYBoQrzVXpTvpqUt63JM4C5doWfdzkJE2ybdwxPPKqcGUV_Si2NtzfM0V0GD9xiNXzESu7lzIs_4qMaTj4geDzajQOVFV2Yj_WxaD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：万户OA
- **收录日期**：2025-09-19
- **PoC 状态**：Not yet public

## 描述

万户OA存在任意文件上传漏洞，攻击者可以访问恶意链接使服务器下载恶意文件，从而达到上传文件目的，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/pocwiki/blob/main/%E4%B8%87%E6%88%B7OA-upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-91449
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-067391
- https://cn-sec.com/archives/17049.html
- https://www.ddpoc.com/DVB-2024-6862.html
- https://stack.chaitin.com/techblog/detail/180
- https://qkl.seebug.org/appdir/ezOFFICE
- https://www.zixuephp.com/html/hkgf/2015_04/28356.html

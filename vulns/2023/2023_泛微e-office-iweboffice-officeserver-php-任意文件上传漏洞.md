---
title: 泛微E-Office /iweboffice/officeserver.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 泛微
product: 泛微E-Office
published: '2023-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lSuxvhgwOGS1Un2rmCSMGidKP97b3gYTWIlfkX2WUnRai-BmcU5z1cBDnrCCiqxsdapX6cRSb6GCwxQjL5uJPQPbxtm1eoKljZmm3B7_5FLNF0ygLxTW
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Office-OfficeServer.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/eoffice-iWebOffice-OfficeServer-rce.html
- https://bbs.chaitin.cn/topic/37
- https://qkl.seebug.org/vuldb/ssvid-90460
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Office10-OfficeServer%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Office%20OfficeServer.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0125638
- https://mrxn.net/jswz/eoffice-iWebOffice-OfficeServer-fileread.html
---

# 泛微E-Office /iweboffice/officeserver.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lSuxvhgwOGS1Un2rmCSMGidKP97b3gYTWIlfkX2WUnRai-BmcU5z1cBDnrCCiqxsdapX6cRSb6GCwxQjL5uJPQPbxtm1eoKljZmm3B7_5FLNF0ygLxTW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：泛微E-Office
- **收录日期**：2023-03-27
- **PoC 状态**：Not yet public

## 描述

泛微协同办公系统 /iweboffice/officeserver.php 文件TEMPLATE参数任意文件上传漏洞，可以上传恶意文件到服务器，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-Office-OfficeServer.php-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/eoffice-iWebOffice-OfficeServer-rce.html
- https://bbs.chaitin.cn/topic/37
- https://qkl.seebug.org/vuldb/ssvid-90460
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Office10-OfficeServer%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Office%20OfficeServer.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0125638
- https://mrxn.net/jswz/eoffice-iWebOffice-OfficeServer-fileread.html

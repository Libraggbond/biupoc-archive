---
title: 万户OA /download_ftp.jsp 路径存在任意文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 万户
product: 万户OA
published: '2022-11-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nZvtQphg3oqa-CeuaoqajO7kdDmJtIYyUw1vMVsUr7i5DfMKPZVtbYUV03X6CfMc6qlCNapfk2ilqDWKAL8UAzyCyPTQQqH5eA6b2CaNM-wNJM1hYuC92Y5Z
references:
- https://www.cnblogs.com/pursue-security/p/17677460.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7-ezOFFICE-download_ftp.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20download_ftp.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-download_ftp.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-89567
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0105462
- https://buaq.net/go-155255.html
---

# 万户OA /download_ftp.jsp 路径存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nZvtQphg3oqa-CeuaoqajO7kdDmJtIYyUw1vMVsUr7i5DfMKPZVtbYUV03X6CfMc6qlCNapfk2ilqDWKAL8UAzyCyPTQQqH5eA6b2CaNM-wNJM1hYuC92Y5Z) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：万户OA
- **收录日期**：2022-11-25
- **PoC 状态**：Not yet public

## 描述

万户OA download_ftp.jsp文件存在任意文件下载漏洞，攻击者通过漏洞可以下载服务器上的任意文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17677460.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7-ezOFFICE-download_ftp.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20download_ftp.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-download_ftp.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-89567
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0105462
- https://buaq.net/go-155255.html

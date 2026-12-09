---
title: 万户OA download.jsp 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 万户
product: 万户OA
published: '2024-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Az-sg-40ZJvIlCvSCOHveYXd2LbLVwrRh2jzcs6LyvUf7sM19bNZX_Lb3uIiQMYlbZpjid4lvoiVcBjqQwyRfoTOje9FLZE0Dw
references:
- https://www.secevery.com/toBugInfo?id=1861362985601908737
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2014-063832
- https://www.cnblogs.com/pursue-security/p/17677460.html
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20download_ftp.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-download_old.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/1237.html
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DownloadServlet%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
---

# 万户OA download.jsp 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Az-sg-40ZJvIlCvSCOHveYXd2LbLVwrRh2jzcs6LyvUf7sM19bNZX_Lb3uIiQMYlbZpjid4lvoiVcBjqQwyRfoTOje9FLZE0Dw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：万户OA
- **收录日期**：2024-11-26
- **PoC 状态**：Not yet public

## 描述

文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1861362985601908737
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2014-063832
- https://www.cnblogs.com/pursue-security/p/17677460.html
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20download_ftp.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-download_old.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/1237.html
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DownloadServlet%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html

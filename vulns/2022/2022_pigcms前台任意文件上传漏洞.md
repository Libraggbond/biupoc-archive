---
title: pigcms前台任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: pigcms
published: '2022-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7Le-FkbhYLf6NNejSUn4ske2NoplVqm6THUfRt8SyyI77ZAQ3s9Q8BqwNYyrBQEdt9s5ExyitVr8JX_2speY
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/PigCMS-action_flashUpload-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/hackzkaq/article/details/133746523
- https://avd.aliyun.com/detail?id=AVD-2023-43269
- https://cn-sec.com/archives/2066300.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-43269
- https://github.com/thatformat/Hvv2023/blob/main/PigCMS%20action_flashUpload%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.txt
- https://www.saury.net/2775.html
- https://github.com/xhs-d/PigCMS
- https://cve.imfht.com/detail/CVE-2023-43269?lang=en
- https://zhuanlan.zhihu.com/p/650270767
---

# pigcms前台任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7Le-FkbhYLf6NNejSUn4ske2NoplVqm6THUfRt8SyyI77ZAQ3s9Q8BqwNYyrBQEdt9s5ExyitVr8JX_2speY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：pigcms
- **收录日期**：2022-04-26
- **PoC 状态**：Not yet public

## 描述

pigcms在manage/admin.php存在未授权的任意文件上传漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/PigCMS-action_flashUpload-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/hackzkaq/article/details/133746523
- https://avd.aliyun.com/detail?id=AVD-2023-43269
- https://cn-sec.com/archives/2066300.html
- https://nvd.nist.gov/vuln/detail/CVE-2023-43269
- https://github.com/thatformat/Hvv2023/blob/main/PigCMS%20action_flashUpload%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.txt
- https://www.saury.net/2775.html
- https://github.com/xhs-d/PigCMS
- https://cve.imfht.com/detail/CVE-2023-43269?lang=en
- https://zhuanlan.zhihu.com/p/650270767

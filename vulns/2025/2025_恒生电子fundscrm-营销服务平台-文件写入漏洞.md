---
title: 恒生电子fundscrm（营销服务平台）文件写入漏洞
cve: ''
severity: 严重
type: 文件写入
vendor: ''
product: 恒生电子fundscrm
published: '2025-07-14 16:36:36'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wMnoMP34VXk6vRE64LWEWkfXd-ScNRdbZQOpKCd5owpOjG_ecMMsDXeUA2dME74XRe-cC1-_2H_-XOLLZ5Pvhv_ovP97uG_QiBmbDKYjSuii2-h4HcIKABc
references:
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0141415
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0141415
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2016-0202992
---

# 恒生电子fundscrm（营销服务平台）文件写入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wMnoMP34VXk6vRE64LWEWkfXd-ScNRdbZQOpKCd5owpOjG_ecMMsDXeUA2dME74XRe-cC1-_2H_-XOLLZ5Pvhv_ovP97uG_QiBmbDKYjSuii2-h4HcIKABc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件写入
- **影响产品**：恒生电子fundscrm
- **收录日期**：2025-07-14 16:36:36
- **PoC 状态**：Not yet public

## 描述

文件写入漏洞是指攻击者通过某种方式向服务器写入恶意文件，从而可能导致服务器被控制、数据被篡改或删除、服务被中断等严重后果。这种漏洞通常是由于应用程序对用户输入的文件名、路径或内容没有进行严格的验证和过滤，或者对文件上传功能的权限控制不够严格，使得攻击者能够上传恶意脚本或修改服务器上的文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0141415
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0141415
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2016-0202992

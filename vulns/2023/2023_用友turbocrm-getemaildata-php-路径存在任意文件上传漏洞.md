---
title: 用友TurboCRM /getemaildata.php 路径存在任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 用友
product: 用友TurboCRM
published: '2023-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7PIVp4CJ3fje8xrfDdeGwEp5-ORdjmNOaNC--_QI4P6fapv-5t8ql37qFotx34FByOk8cMdW6YZzkHis_eNPfyPVaWeoxPLGDhfQrW8Gkd6x8QH557gmrZb44gPugID6
references:
- https://www.cnblogs.com/pursue-security/p/17685217.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BU8-CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fgetemaildata.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/658375609
- https://blog.csdn.net/weixin_68647219/article/details/133638721
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8%20CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20getemaildata.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.cnblogs.com/kalixcn/p/18081481
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/yonyou/yonyou-u8-crm-fileupload.yaml
- https://cn-sec.com/archives/1953803.html
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0137503
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0137503
---

# 用友TurboCRM /getemaildata.php 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7PIVp4CJ3fje8xrfDdeGwEp5-ORdjmNOaNC--_QI4P6fapv-5t8ql37qFotx34FByOk8cMdW6YZzkHis_eNPfyPVaWeoxPLGDhfQrW8Gkd6x8QH557gmrZb44gPugID6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：用友TurboCRM
- **收录日期**：2023-03-24
- **PoC 状态**：Not yet public

## 描述

用友TurboCRM /getemaildata.php 路径存在任意文件上传漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17685217.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BU8-CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fgetemaildata.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/658375609
- https://blog.csdn.net/weixin_68647219/article/details/133638721
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8%20CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20getemaildata.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.cnblogs.com/kalixcn/p/18081481
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/yonyou/yonyou-u8-crm-fileupload.yaml
- https://cn-sec.com/archives/1953803.html
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0137503
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0137503

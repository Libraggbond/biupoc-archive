---
title: 万户OA multiuploadfile.jsp 任意文件上传漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: 万户
product: 万户OA
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/u7N4bPnEDQkZXfd5Jn2qYjP7W4IH-1gnd5wMI_2MvLBtxzCKnpIcj72Na44LbfRRguscN7gy3rJhcDv1_vmjxoxODq3D5Q8F2RwkSgwkgpA
references:
- https://github.com/zan8in/pocwiki/blob/main/%E4%B8%87%E6%88%B7OA-upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/1244.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-OfficeServer.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-91443
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20fileUpload.controller%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://www.zixuephp.com/html/hkgf/2015_04/28356.html
- https://www.ddpoc.com/poc/DVB-2023-5073.html
---

# 万户OA multiuploadfile.jsp 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u7N4bPnEDQkZXfd5Jn2qYjP7W4IH-1gnd5wMI_2MvLBtxzCKnpIcj72Na44LbfRRguscN7gy3rJhcDv1_vmjxoxODq3D5Q8F2RwkSgwkgpA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：万户OA
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

万户OA multiuploadfile.jsp中存在任意文件上传漏洞，此漏洞是由于未充分验证用户输入的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/pocwiki/blob/main/%E4%B8%87%E6%88%B7OA-upload%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/1244.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E4%B8%87%E6%88%B7OA-OfficeServer.jsp-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://qkl.seebug.org/vuldb/ssvid-91443
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20fileUpload.controller%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://www.zixuephp.com/html/hkgf/2015_04/28356.html
- https://www.ddpoc.com/poc/DVB-2023-5073.html

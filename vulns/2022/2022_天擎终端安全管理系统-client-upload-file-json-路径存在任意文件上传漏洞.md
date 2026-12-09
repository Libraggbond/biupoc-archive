---
title: 天擎终端安全管理系统 /client_upload_file.json 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 天擎终端安全管理系统
published: '2022-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KqGBmuNmCf_GZQwcdrDwHwH2CE45qtA2dsMmHDDiY9QUABAMW-jE2dvn04yEh3sIGbKLa507Jk1_z-Xxi51T7KOcQYeok9sDQ1c0i9DLDSGP-TUAUpWVN5Uzta4NL_Hb9SpMEcA3noR9f82kMEsYiWkfAZOJ9Gs
references:
- https://stack.chaitin.com/vuldb/detail/1681f9b9-4d0c-485b-bb1e-e76f9c0f687a
- https://github.com/MY0723/2022-Hvv-POC/blob/main/%E5%A5%87%E5%AE%89%E4%BF%A1%20%E5%A4%A9%E6%93%8E%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20client_upload_file.json%20getshell.md
- https://blog.csdn.net/qq_36618918/article/details/135652094
- https://zone.ci/aliyun/ali_nonvd/244923.html
- https://avd.aliyun.com/detail?id=AVD-2022-1401847
- https://github.com/AboSteam/POPC/blob/main/%E5%A5%87%E5%AE%89%E4%BF%A1%E5%A4%A9%E6%93%8Erptsvr%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://cn-sec.com/archives/2417122.html
- https://cn-sec.com/archives/2429762.html
- https://cn-sec.com/archives/2421288.html
- https://github.com/gmh5225/CVE-2022-HW-POC/blob/main/360%20%E5%A4%A9%E6%93%8E%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.hackjie.com/docs/3225.html
---

# 天擎终端安全管理系统 /client_upload_file.json 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KqGBmuNmCf_GZQwcdrDwHwH2CE45qtA2dsMmHDDiY9QUABAMW-jE2dvn04yEh3sIGbKLa507Jk1_z-Xxi51T7KOcQYeok9sDQ1c0i9DLDSGP-TUAUpWVN5Uzta4NL_Hb9SpMEcA3noR9f82kMEsYiWkfAZOJ9Gs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：天擎终端安全管理系统
- **收录日期**：2022-12-09
- **PoC 状态**：Not yet public

## 描述

奇安信天擎终端安全管理系统是面向政企单位推出的一体化终端安全产品解决方案。该产品集防病毒、终端安全管控、终端准入、终端审计、外设管控、EDR等功能于一体，兼容不同操作系统和计算平台，帮助客户实现平台一体化、功能一体化、数据一体化的终端安全立体防护。奇安信天擎终端安全管理系统控制台存在远程命令执行漏洞，攻击者可以利用该漏洞通过向控制台服务器的80端口发送特定构造的请求，上传后门文件，实现在控制台服务器执行任意命令从而控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/1681f9b9-4d0c-485b-bb1e-e76f9c0f687a
- https://github.com/MY0723/2022-Hvv-POC/blob/main/%E5%A5%87%E5%AE%89%E4%BF%A1%20%E5%A4%A9%E6%93%8E%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20client_upload_file.json%20getshell.md
- https://blog.csdn.net/qq_36618918/article/details/135652094
- https://zone.ci/aliyun/ali_nonvd/244923.html
- https://avd.aliyun.com/detail?id=AVD-2022-1401847
- https://github.com/AboSteam/POPC/blob/main/%E5%A5%87%E5%AE%89%E4%BF%A1%E5%A4%A9%E6%93%8Erptsvr%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://cn-sec.com/archives/2417122.html
- https://cn-sec.com/archives/2429762.html
- https://cn-sec.com/archives/2421288.html
- https://github.com/gmh5225/CVE-2022-HW-POC/blob/main/360%20%E5%A4%A9%E6%93%8E%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://www.hackjie.com/docs/3225.html

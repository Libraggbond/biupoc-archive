---
title: ComfyUI follow_symlinks 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: ComfyUI
published: '2024-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-XMTYvU4IO2Z0-UMesUj4sqPFa_3paWRysPSiAlVNrcB_TvPFTNrF9NnO7sInat4Vd6fsW0okhfnthVduvEqlJsxGLSR
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/omfyUI/omfyUI%20follow_symlinks%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1864624481916207106
- https://cn-sec.com/archives/2601614.html
- https://github.com/gobysec/GobyVuls/blob/master/ComfyUI_follow_symlinks_File_Read_Vulnerability_(CVE-2024-23334).md
- https://zone.ci/aliyun/ali_nonvd/364906.html
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/comfyui/comfyui-lfi.yaml
- https://avd.aliyun.com/high-risk/list?page=8
- https://www.secrss.com/articles/76089
- https://github.com/comfyanonymous/ComfyUI/pull/2902
---

# ComfyUI follow_symlinks 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-XMTYvU4IO2Z0-UMesUj4sqPFa_3paWRysPSiAlVNrcB_TvPFTNrF9NnO7sInat4Vd6fsW0okhfnthVduvEqlJsxGLSR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：ComfyUI
- **收录日期**：2024-12-05
- **PoC 状态**：Not yet public

## 描述

ComfyUI 是 一个基于节点流程的 Stable Diffusion 操作界面,可以通过流程,实现了更加精准的工作流定制和完善的可复现性。2024年互联网上披露其存在文件读取漏洞，攻击者可在无需登陆的情况下读取遍历系统上的文件，造成敏感信息泄漏。参考链接：https://github.com/comfyanonymous/ComfyUI/pull/2902

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/omfyUI/omfyUI%20follow_symlinks%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1864624481916207106
- https://cn-sec.com/archives/2601614.html
- https://github.com/gobysec/GobyVuls/blob/master/ComfyUI_follow_symlinks_File_Read_Vulnerability_(CVE-2024-23334).md
- https://zone.ci/aliyun/ali_nonvd/364906.html
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/comfyui/comfyui-lfi.yaml
- https://avd.aliyun.com/high-risk/list?page=8
- https://www.secrss.com/articles/76089
- https://github.com/comfyanonymous/ComfyUI/pull/2902

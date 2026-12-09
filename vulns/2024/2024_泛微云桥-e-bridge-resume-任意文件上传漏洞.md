---
title: 泛微云桥 e-Bridge resume 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 泛微
product: 泛微云桥
published: '2024-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7eKHrPkGY_RccG5F6pPMKJAF9OPsS5mlMU4U6w00C6T7PbX3PCj7bJSZaPdsV3i97WQ9dxIxxFid4Iq_wpW-_Vins3woRynEHZMyZhZ5tNY
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%E4%BA%91%E6%A1%A5(e-Bridge)%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3addResume%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_46604997/article/details/141643953
- https://cloud.tencent.com/developer/article/2443512
- http://www.bmth666.cn/2024/08/17/%E6%B3%9B%E5%BE%AE%E4%BA%91%E6%A1%A5e-Bridge-addResume-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/index.html
- https://blog.csdn.net/qq_18193739/article/details/141369602
- https://cn-sec.com/archives/3038470.html
- https://git.masonliu.com/MasonLiu/Poc_Scanner/raw/tag/1.1.1%E7%89%88%E6%9C%AC/poc/OA-Poc/eBridge-addResume-upload.yaml
- https://cn-sec.com/archives/3059002.html
- https://blog.csdn.net/shelter1234567/article/details/147796297
---

# 泛微云桥 e-Bridge resume 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7eKHrPkGY_RccG5F6pPMKJAF9OPsS5mlMU4U6w00C6T7PbX3PCj7bJSZaPdsV3i97WQ9dxIxxFid4Iq_wpW-_Vins3woRynEHZMyZhZ5tNY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：泛微云桥
- **收录日期**：2024-08-05
- **PoC 状态**：Not yet public

## 描述

泛微云桥存在任意文件上传漏洞，ResumeController 模块未对上传文件类型进行严格校验。未授权的攻击者可以通过构造特定的 multipart 请求，上传任意文件，从而绕过文件类型限制。利用 /wxclient/app/recruit/resume/addResume 接口，攻击者能够上传并执行恶意文件，最终实现远程命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%E4%BA%91%E6%A1%A5(e-Bridge)%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3addResume%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_46604997/article/details/141643953
- https://cloud.tencent.com/developer/article/2443512
- http://www.bmth666.cn/2024/08/17/%E6%B3%9B%E5%BE%AE%E4%BA%91%E6%A1%A5e-Bridge-addResume-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/index.html
- https://blog.csdn.net/qq_18193739/article/details/141369602
- https://cn-sec.com/archives/3038470.html
- https://git.masonliu.com/MasonLiu/Poc_Scanner/raw/tag/1.1.1%E7%89%88%E6%9C%AC/poc/OA-Poc/eBridge-addResume-upload.yaml
- https://cn-sec.com/archives/3059002.html
- https://blog.csdn.net/shelter1234567/article/details/147796297

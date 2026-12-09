---
title: WordPress plugin Post and Page Builder by BoldGrid – Visual Drag and Drop Editor 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Post and Page Builder by BoldGrid
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Tk9Ny5YFTMGLHYVHe_XVyO47qG_awiwVTf7iCQZlw2UDD1nIVTo2kYf9b9jLUXwwcSEYFsNxj2vtQIOWO6-FgSlXLG8AhNcgC53UjIS56dhei2MzdygCw9T_CJkWUK_Bb6AFSRZLLOyLg97tM9PAYRBWsVxWTfLNj_h6KA
references:
- https://patchstack.com/database/wordpress/plugin/post-and-page-builder/vulnerability/wordpress-post-and-page-builder-by-boldgrid-visual-drag-and-drop-editor-plugin-1-27-4-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-22759
- https://wpscan.com/vulnerability/357890dc-1343-4d0c-bb1c-cfa0e89e4a9c/
- https://github.com/BoldGrid/post-and-page-builder/issues/612
- https://cve.imfht.com/detail/CVE-2025-22759?lang=en
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/post-and-page-builder/post-and-page-builder-by-boldgrid-visual-drag-and-drop-editor-plugin-1262-authenticated-contributor-stored-cross-site-scripting
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/post-and-page-builder/post-and-page-builder-by-boldgrid-visual-drag-and-drop-editor-1275-authenticated-contributor-stored-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2024-2888
---

# WordPress plugin Post and Page Builder by BoldGrid – Visual Drag and Drop Editor 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Tk9Ny5YFTMGLHYVHe_XVyO47qG_awiwVTf7iCQZlw2UDD1nIVTo2kYf9b9jLUXwwcSEYFsNxj2vtQIOWO6-FgSlXLG8AhNcgC53UjIS56dhei2MzdygCw9T_CJkWUK_Bb6AFSRZLLOyLg97tM9PAYRBWsVxWTfLNj_h6KA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Post and Page Builder by BoldGrid
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Post and Page Builder by BoldGrid – Visual Drag and Drop Editor 1.27.4版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/post-and-page-builder/vulnerability/wordpress-post-and-page-builder-by-boldgrid-visual-drag-and-drop-editor-plugin-1-27-4-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-22759
- https://wpscan.com/vulnerability/357890dc-1343-4d0c-bb1c-cfa0e89e4a9c/
- https://github.com/BoldGrid/post-and-page-builder/issues/612
- https://cve.imfht.com/detail/CVE-2025-22759?lang=en
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/post-and-page-builder/post-and-page-builder-by-boldgrid-visual-drag-and-drop-editor-plugin-1262-authenticated-contributor-stored-cross-site-scripting
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/post-and-page-builder/post-and-page-builder-by-boldgrid-visual-drag-and-drop-editor-1275-authenticated-contributor-stored-cross-site-scripting
- https://nvd.nist.gov/vuln/detail/CVE-2024-2888

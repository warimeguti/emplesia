<?php
/**
 * Emplesia theme functions.
 *
 * @package emplesia
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'EMPLESIA_VERSION', '0.1.1' );

/**
 * Theme supports and editor styles.
 */
function emplesia_setup() {
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'responsive-embeds' );
	add_theme_support( 'editor-styles' );
	add_editor_style( 'assets/css/site.css' );
	remove_theme_support( 'core-block-patterns' );
}
add_action( 'after_setup_theme', 'emplesia_setup' );

/**
 * Front-end styles and script.
 */
function emplesia_assets() {
	wp_enqueue_style( 'emplesia-site', get_theme_file_uri( 'assets/css/site.css' ), array(), (string) filemtime( get_theme_file_path( 'assets/css/site.css' ) ) );
	wp_enqueue_script( 'emplesia-site', get_theme_file_uri( 'assets/js/site.js' ), array(), (string) filemtime( get_theme_file_path( 'assets/js/site.js' ) ), array( 'strategy' => 'defer', 'in_footer' => true ) );
}
add_action( 'wp_enqueue_scripts', 'emplesia_assets' );

/**
 * Favicon (used until a Site Icon is set in Settings > General).
 */
function emplesia_favicon() {
	if ( has_site_icon() ) {
		return;
	}
	printf( '<link rel="icon" type="image/png" href="%s">' . "\n", esc_url( get_theme_file_uri( 'assets/img/favicon.png' ) ) );
}
add_action( 'wp_head', 'emplesia_favicon' );

/**
 * Light YouTube embeds: show a thumbnail and a play button, and load the
 * video only when someone taps it. Saves mobile data.
 *
 * @param string $content Block HTML.
 * @param array  $block   Block data.
 * @return string
 */
function emplesia_lite_youtube( $content, $block ) {
	if ( is_admin() || empty( $block['attrs']['url'] ) ) {
		return $content;
	}
	$url = $block['attrs']['url'];
	if ( ! preg_match( '~(?:youtube\.com/(?:watch\?v=|embed/|shorts/)|youtu\.be/)([A-Za-z0-9_-]{6,})~', $url, $m ) ) {
		return $content;
	}
	$id      = $m[1];
	$caption = '';
	if ( preg_match( '~<figcaption[^>]*>(.*?)</figcaption>~s', $content, $c ) ) {
		$caption = '<figcaption class="wp-element-caption">' . wp_kses_post( $c[1] ) . '</figcaption>';
	}
	return sprintf(
		'<figure class="wp-block-embed is-provider-youtube emplesia-video"><div class="video" data-youtube="%1$s"><img src="https://i.ytimg.com/vi/%1$s/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><button type="button" class="play" aria-label="%2$s"><span></span></button></div>%3$s</figure>',
		esc_attr( $id ),
		esc_attr__( 'Play video (loads from YouTube)', 'emplesia' ),
		$caption
	);
}
add_filter( 'render_block_core/embed', 'emplesia_lite_youtube', 10, 2 );

/**
 * Story cards: drop the "By NAME" line that many blog posts start with,
 * so the card summary starts with the story itself.
 *
 * @param string $text Excerpt.
 * @return string
 */
function emplesia_clean_excerpt( $text ) {
	// Blog posts start "By FIRSTNAME SURNAME" before the story: drop those first three words.
	return preg_replace( '/^[\s\x{00A0}]*By[\s\x{00A0}]+\S+[\s\x{00A0}]+\S+[\s\x{00A0}]+(?=[A-Z])/u', '', $text );
}
add_filter( 'get_the_excerpt', 'emplesia_clean_excerpt', 20 );

/**
 * Shorter automatic excerpts for cards.
 */
function emplesia_excerpt_length() {
	return 28;
}
add_filter( 'excerpt_length', 'emplesia_excerpt_length', 20 );
